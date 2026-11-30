"""Asynchronous update ingestion with persistent cursors, duplicate filtering and bounded gap recovery."""

from __future__ import annotations

import asyncio
import logging
import time
from collections import deque
from collections.abc import AsyncGenerator, Awaitable, Callable, Iterable
from contextlib import suppress
from contextvars import ContextVar
from dataclasses import dataclass, replace
from hashlib import sha256
from typing import Any, TypeVar, cast, overload

from miniproto.config import ClientConfig
from miniproto.config import UpdateQueueOverflowPolicy as UpdateQueueOverflowPolicy
from miniproto.errors import ClientDisconnected, FloodWait, InternalServerError, RequestTimeout, RpcTimeout
from miniproto.invoke import load_session_record
from miniproto.observability import emit_event, get_logger, record_metric
from miniproto.raw import functions, types
from miniproto.raw.base import TLObject
from miniproto.session.models import PeerCacheEntry, SessionRecord
from miniproto.session.peer_aliases import normalize_username, peer_usernames
from miniproto.session.peer_merge import _full_observation_revision, merge_peer_entry
from miniproto.session.storage import SessionStorage
from miniproto.types import Message, NewMessage, Peer, Update
from miniproto.updates.state import (
    DuplicateTracker,
    EntityReference,
    UpdateCursor,
    coerce_update_datetime,
    metadata_with_duplicate_keys,
)

UpdateT = TypeVar("UpdateT", bound=Update)
UpdateHandler = Callable[[UpdateT], Awaitable[None] | None]
UpdateInvoker = Callable[[object], Awaitable[object]]
_LOGGER = get_logger("updates")
_INITIAL_RECOVERY_RETRY_DELAY = 1.0
_DISPATCHING_EVENTS: ContextVar[deque[Update] | None] = ContextVar("miniproto_dispatching_events", default=None)


@dataclass(frozen=True, slots=True)
class RawUpdateUnit:
    """One raw update paired with an optional enclosing-container timestamp.

    Attributes:
        raw: Decoded Telegram update, message or envelope payload.
        date: Optional date inherited from an enclosing update container.
    """

    raw: object
    date: object | None = None


@dataclass(frozen=True, slots=True)
class _RpcResultPts:
    """Counters returned by a local write, associated with its destination message box.

    Attributes:
        pts: Counter after the server applied the request.
        pts_count: Number of events covered by the result.
        channel_id: Destination channel ID or None for the common message box.
        date: Server timestamp if present on the RPC result.
    """

    pts: int
    pts_count: int
    channel_id: int | None
    date: object | None


@dataclass(slots=True)
class _CommittedEvents:
    """Events whose RPC response has already committed its update state.

    Attributes:
        events: Normalized events awaiting delivery to consumers.
    """

    events: list[Update]


class UpdateManager:
    """Process Telegram updates into public events while persisting recovery state.

    Args:
        config: Client configuration defining queue capacities, overflow policy and duplicate-window size.
        storage: Session storage used to load and atomically persist update cursors and discovered entities.
        invoke: Async raw-RPC invoker used for ``updates.getState`` and difference recovery.

    Lifecycle:
        ``start`` restores state and launches a raw-update drainer. ``stop`` cancels that drainer and leaves the public queue open. A waiting ``iter_updates`` consumer stays blocked until cancellation or a future event.

    Persistence:
        Raw processing serializes cursor, entity and duplicate changes under a state lock, then persists them before queueing public events or calling handlers. Delivery can fail after persistence, so cursor state cannot prove that an application handled an update.
    """

    def __init__(self, config: ClientConfig, storage: SessionStorage, invoke: UpdateInvoker) -> None:
        """Initialize bounded raw/public queues and uninitialized persistent cursor state.

        Args:
            config: Client queue capacities, overflow policy and duplicate-window settings.
            storage: Session storage used to load and atomically persist cursor state.
            invoke: Async raw-RPC callable used for state and difference recovery.
        """
        self._config = config
        self._storage = storage
        self._invoke = invoke
        self._updates: asyncio.Queue[Update] = asyncio.Queue(maxsize=config.update_queue_size)
        self._raw_updates: asyncio.Queue[object] = asyncio.Queue(maxsize=config.update_queue_size)
        self._handlers: dict[type[Update], list[UpdateHandler[Any]]] = {}
        self._iterator_count = 0
        self._task: asyncio.Task[None] | None = None
        self._difference_needed = False
        self._difference_timer: asyncio.TimerHandle | None = None
        self._difference_retry_delay = _INITIAL_RECOVERY_RETRY_DELAY
        self._dispatching_events: deque[Update] | None = None
        self._state_lock = asyncio.Lock()
        self._cursor: UpdateCursor | None = None
        self._duplicates = DuplicateTracker(max_size=config.update_duplicate_window)
        self._pending_entities: list[tuple[EntityReference, PeerCacheEntry | None]] = []

    @property
    def handlers(self) -> dict[type[Update], list[UpdateHandler[Any]]]:
        """Return the mutable mapping of registered update types to handlers."""
        return self._handlers

    async def start(self) -> None:
        """Restore persistent state and start draining queued raw updates.

        Repeated calls retain the existing drainer when it is still running. A failed load propagates and no new drainer is started.
        """
        started = time.perf_counter()
        await self._ensure_loaded()
        if self._task is None or self._task.done():
            self._task = asyncio.create_task(self._drain_raw_updates())
        _emit_update_event(
            "updates.start",
            started,
            outcome="success",
            queue_size=self._config.update_queue_size,
            overflow=self._config.update_queue_overflow,
        )

    async def stop(self) -> None:
        """Cancel and await the raw-update drainer without closing either queue.

        Cancellation while a raw item is being processed can interrupt that processing. If an already-completed drainer failed, this method re-raises its exception.

        Raises:
            Exception: The completed drainer's exception, if any.
        """
        started = time.perf_counter()
        task = self._task
        self._task = None
        self._cancel_difference_retry()
        self._difference_retry_delay = _INITIAL_RECOVERY_RETRY_DELAY
        if task is None:
            _emit_update_event("updates.stop", started, outcome="success", had_task=False)
            return
        if task.done():
            exc = task.exception()
            if exc is not None:
                _emit_update_event(
                    "updates.stop", started, outcome="error", error_type=type(exc).__name__, had_task=True
                )
                raise exc
            _emit_update_event("updates.stop", started, outcome="success", had_task=True)
            return
        if task is asyncio.current_task() or (
            self._dispatching_events is not None and _DISPATCHING_EVENTS.get() is self._dispatching_events
        ):
            # The drainer finishes as soon as this handler releases it
            return
        task.cancel()
        with suppress(asyncio.CancelledError):
            await task
        _emit_update_event("updates.stop", started, outcome="success", had_task=True)

    async def _reset_session_state(self) -> None:
        """Discard the stopped account's state and queued events while retaining subscribers"""
        async with self._state_lock:
            if self._task is not None:
                raise RuntimeError("session reset requires a stopped update manager")
            self._cursor = None
            self._difference_needed = False
            self._duplicates = DuplicateTracker(max_size=self._config.update_duplicate_window)
            self._pending_entities.clear()
            while not self._raw_updates.empty():
                self._raw_updates.get_nowait()
            while not self._updates.empty():
                self._updates.get_nowait()

    async def wait_stopped(self) -> None:
        """Wait for the current drainer to stop, propagating its processing failure

        Call after ``start`` and before ``stop``. Normal shutdown completes the wait. Cancelling this wait leaves the drainer running. Restarting the manager creates a new drainer and requires a new wait.

        Raises:
            RuntimeError: If no drainer has been started or it has already been stopped.
            Exception: The current drainer's processing failure, including queue or handler errors.
        """
        task = self._task
        if task is None:
            raise RuntimeError("update manager is not running")
        try:
            await asyncio.shield(task)
        except asyncio.CancelledError:
            waiter = asyncio.current_task()
            if not task.cancelled() or (waiter is not None and waiter.cancelling()):
                raise

    async def feed_raw_update(self, raw_update: object) -> None:
        """Offer a raw Telegram update to the bounded background-processing queue.

        Queue-full behavior is controlled by ``ClientConfig.update_queue_overflow``: ``"raise"`` propagates ``asyncio.QueueFull``, ``"drop_newest"`` discards this update ``"drop_oldest"`` replaces the oldest queued update and ``"wait"`` waits for capacity.

        Args:
            raw_update: Decoded Telegram update or update-container object to enqueue.

        Raises:
            Exception: An already-failed drainer's exception, before accepting another raw update.
        """
        if self._task is not None and self._task.done():
            self._task.result()
        await self._offer_queue(self._raw_updates, raw_update)

    def _request_difference(self) -> None:
        """Schedule recovery after a new MTProto session with a known account cursor"""
        self._cancel_difference_retry()
        if self._cursor is not None and self._cursor.pts and self._task is not None:
            self._difference_needed = True
            if self._raw_updates.empty():
                self._raw_updates.put_nowait(types.UpdatesTooLong())

    def _cancel_difference_retry(self) -> None:
        """Cancel a delayed recovery when stopping or when another event requests it sooner"""
        if self._difference_timer is not None:
            self._difference_timer.cancel()
            self._difference_timer = None

    def _retry_difference_later(self, error: Exception) -> None:
        """Retry a failed difference after a temporary connection or Telegram error.

        Args:
            error: Failure raised while fetching pending updates.
        """
        if not isinstance(
            error, OSError | ClientDisconnected | RequestTimeout | RpcTimeout | InternalServerError | FloodWait
        ):
            return
        delay = (
            max(self._difference_retry_delay, error.seconds)
            if isinstance(error, FloodWait)
            else self._difference_retry_delay
        )
        self._cancel_difference_retry()
        self._difference_timer = asyncio.get_running_loop().call_later(delay, self._request_difference)
        self._difference_retry_delay = min(60.0, self._difference_retry_delay * 2)

    async def _feed_rpc_result(self, request: object, result: object) -> None:
        """Apply RPC-returned counters before returning a successful result to the caller.

        Args:
            request: Originating RPC, used to identify a channel-specific counter.
            result: Decoded Telegram response.
        """
        if isinstance(
            result, types.UpdateShortSentMessage | types.MessagesAffectedMessages | types.MessagesAffectedHistory
        ):
            destination = getattr(request, "channel", None) or getattr(request, "peer", None)
            result = _RpcResultPts(
                result.pts, result.pts_count, getattr(destination, "channel_id", None), getattr(result, "date", None)
            )
        elif not isinstance(
            result,
            types.Updates
            | types.UpdatesCombined
            | types.UpdatesTooLong
            | types.UpdateShort
            | types.UpdateShortMessage
            | types.UpdateShortChatMessage,
        ):
            return
        try:
            events = await self._commit_updates((result,))
            if (
                events
                and self._config.update_queue_overflow == "wait"
                and self._raw_updates.full()
                and self._dispatching_events is not None
                and _DISPATCHING_EVENTS.get() is self._dispatching_events
            ):
                # A handler or its child RPC cannot wait for capacity on its own drainer
                self._dispatching_events.extend(events)
            elif events:
                await self.feed_raw_update(_CommittedEvents(events))
        except Exception as exc:
            # A successful write must never look retryable because local update processing failed
            _LOGGER.error("Could not apply RPC updates: %s", type(exc).__name__)
            record_metric("updates.processing_errors", 1, attributes={"error_type": type(exc).__name__})
            self._request_difference()

    async def handle_raw_update(self, raw_update: object) -> None:
        """Process one raw update inline, persist its state, then emit its public events.

        Gap recovery and cursor mutation use the manager's state lock. Recovered events are date-ordered within a difference response. Independent input calls have no global delivery-order guarantee.

        Args:
            raw_update: Decoded Telegram update or update-container object to process.

        Raises:
            Exception: Propagates storage, RPC, gap-recovery, queue and handler failures.
        """
        started = time.perf_counter()
        events = await self._commit_updates((raw_update,))
        for event in events:
            await self.emit_update(event)
        _emit_update_event(
            "updates.handle_raw", started, outcome="success", raw_type=type(raw_update).__name__, emitted=len(events)
        )

    async def _commit_updates(self, raw_updates: tuple[object, ...] | list[object]) -> list[Update]:
        """Commit queued updates together and return their public events in input order.

        Args:
            raw_updates: Raw updates, differences, or RPC counters ready for processing.
        """
        async with self._state_lock:
            await self._ensure_loaded()
            baseline = self._current_cursor()
            try:
                events: list[Update] = []
                changed = False
                for raw_update in raw_updates:
                    if isinstance(raw_update, _CommittedEvents):
                        events.extend(raw_update.events)
                    else:
                        events.extend(await self._process_raw_update(raw_update))
                        changed = True
                if changed:
                    await self._persist_cursor()
            except asyncio.CancelledError:
                # A backend may have completed its write before delivering cancellation
                self._cursor = None
                raise
            except Exception:
                self._restore_cursor(baseline)
                raise
            finally:
                self._pending_entities.clear()
        return events

    async def emit_update(self, update: Update) -> None:
        """Offer a normalized update to consumers, then invoke matching handlers sequentially.

        Registered handlers without an active iterator receive updates without retaining iterator copies. Otherwise public-queue admission precedes handlers, and a rejected item is not passed to handlers. Matching registered types are visited in registration-mapping order and each handler is awaited before the next one when it returns an awaitable.

        Args:
            update: Normalized public update to queue and dispatch.

        Raises:
            asyncio.QueueFull: If the public queue is full and policy is ``"raise"``.
            Exception: Propagates a matching handler failure.
        """
        queue_update = self._iterator_count > 0 or not any(self._handlers.values())
        if queue_update and not await self._offer_queue(self._updates, update):
            record_metric(
                "updates.queue_dropped", 1, attributes={"queue": "public", "policy": self._config.update_queue_overflow}
            )
            return
        await self._dispatch_handlers(update)

    async def iter_updates(self) -> AsyncGenerator[Update]:
        """Yield normalized public updates from the FIFO queue until the consumer is cancelled.

        The iterator becomes active on its first ``anext`` and stays active until closed or cancelled, including while its consumer processes an event. Multiple iterators compete for the same queue. Callback-only events emitted before activation are not retained, while clients without handlers retain the bounded pre-iteration backlog.

        Yields:
            Updates accepted by the public queue. Dropped updates and items never processed due to drainer cancellation are not yielded.

        Cancellation:
            Stopping the manager does not end this iterator or wake a waiting consumer.
        """
        self._iterator_count += 1
        try:
            while True:
                yield await self._updates.get()
        finally:
            self._iterator_count -= 1

    @overload
    def on(self, update_type: type[UpdateT]) -> Callable[[UpdateHandler[UpdateT]], UpdateHandler[UpdateT]]:
        """Return a decorator that registers a handler for ``update_type``.

        Args:
            update_type: Normalized update subclass the decorator's handler receives.
        """
        ...

    @overload
    def on(self, update_type: type[UpdateT], handler: UpdateHandler[UpdateT]) -> UpdateHandler[UpdateT]:
        """Register and return ``handler`` for ``update_type``.

        Args:
            update_type: Normalized update subclass matched with ``isinstance``.
            handler: Synchronous or asynchronous callback to register.
        """
        ...

    def on(
        self, update_type: type[UpdateT], handler: UpdateHandler[UpdateT] | None = None
    ) -> UpdateHandler[UpdateT] | Callable[[UpdateHandler[UpdateT]], UpdateHandler[UpdateT]]:
        """Register a handler directly or return a decorator for one update subtype.

        Args:
            update_type: Normalized update subclass to match with ``isinstance``.
            handler: Optional synchronous or asynchronous callback.

        Returns:
            The registered handler or a decorator that registers a supplied handler.
        """

        def register(candidate: UpdateHandler[UpdateT]) -> UpdateHandler[UpdateT]:
            """Append ``candidate`` while preserving handler registration order.

            Args:
                candidate: Synchronous or asynchronous handler to append.
            """
            self._handlers.setdefault(update_type, []).append(candidate)
            return candidate

        if handler is None:
            return register
        return register(handler)

    async def sync_state(self) -> UpdateCursor:
        """Fetch Telegram's current global update state and persist it atomically.

        Returns:
            The loaded cursor after replacing its global PTS, QTS, sequence and date fields.

        Raises:
            TypeError: If ``updates.getState`` does not return ``updates.State``.
            Exception: Propagates RPC and session-storage failures.
        """
        async with self._state_lock:
            await self._ensure_loaded()
            baseline = self._current_cursor()
            try:
                await self._fetch_state()
                await self._persist_cursor()
            except asyncio.CancelledError:
                self._cursor = None
                raise
            except Exception:
                self._restore_cursor(baseline)
                raise
            return self._current_cursor()

    async def _fetch_state(self) -> None:
        """Fetch the current common, secret and sequence cursors while holding the state lock"""
        result = await self._invoke(functions.UpdatesGetState())
        if not isinstance(result, types.UpdatesState):
            raise TypeError("updates.getState returned a non-updates.State result")
        self._set_cursor(
            self._current_cursor().with_state(pts=result.pts, qts=result.qts, seq=result.seq, date=result.date)
        )

    async def _drain_raw_updates(self) -> None:
        """Continuously process raw queue entries until the task is cancelled or fails."""
        drainer = asyncio.current_task()
        while self._task is drainer:
            raw_update = await self._raw_updates.get()
            batch = [raw_update]
            if self._config.update_queue_overflow != "raise":
                for _ in range(min(self._raw_updates.qsize(), 31)):
                    batch.append(self._raw_updates.get_nowait())
            if self._difference_needed:
                self._difference_needed = False
                if not isinstance(raw_update, types.UpdatesTooLong):
                    batch.insert(0, types.UpdatesTooLong())
            try:
                events = await self._commit_updates(batch)
            except Exception as exc:
                if self._config.update_queue_overflow == "raise":
                    raise
                _LOGGER.error("Update processing failed: %s", type(exc).__name__)
                record_metric("updates.processing_errors", 1, attributes={"error_type": type(exc).__name__})
                events = []
                for item in batch:
                    try:
                        events.extend(await self._commit_updates((item,)))
                    except Exception as retry_error:
                        _LOGGER.error("Could not commit update after retry: %s", type(retry_error).__name__)
                        record_metric(
                            "updates.processing_errors", 1, attributes={"error_type": type(retry_error).__name__}
                        )
                        if isinstance(item, types.UpdatesTooLong):
                            self._retry_difference_later(retry_error)
            else:
                if any(isinstance(item, types.UpdatesTooLong) for item in batch):
                    self._cancel_difference_retry()
                    self._difference_retry_delay = _INITIAL_RECOVERY_RETRY_DELAY
            if events:
                pending = deque(events)
                self._dispatching_events = pending
                token = _DISPATCHING_EVENTS.set(pending)
                try:
                    while pending and self._task is drainer:
                        await self.emit_update(pending.popleft())
                finally:
                    _DISPATCHING_EVENTS.reset(token)
                    self._dispatching_events = None

    async def _ensure_loaded(self) -> None:
        """Load cursor, cached entities and bounded duplicate keys from session storage once."""
        if self._cursor is not None:
            return
        payload = await self._storage.load()
        record = load_session_record(payload, self._config.dc_id)
        self._restore_cursor(UpdateCursor.from_record(record, duplicate_window=self._config.update_duplicate_window))

    def _restore_cursor(self, cursor: UpdateCursor) -> None:
        """Restore the cursor and its duplicate window together.

        Args:
            cursor: Last committed update state.
        """
        self._cursor = cursor
        self._duplicates = DuplicateTracker(cursor.duplicate_keys, max_size=self._config.update_duplicate_window)

    async def _persist_cursor(self) -> None:
        """Atomically persist cursor state and peer observations while retaining newer field corrections"""
        cursor = self._current_cursor().with_duplicate_keys(self._duplicates.keys())
        self._cursor = cursor
        observations = tuple(self._pending_entities)

        def persist(payload):
            """Rebuild the session record with the manager's current persisted update state.

            Args:
                payload: Latest stored session mapping supplied by ``storage.mutate``.
            """
            record = load_session_record(payload, self._config.dc_id)
            peers = _merge_observed_peers(record.peers, observations) if observations else record.peers
            return SessionRecord(
                dc_id=record.dc_id,
                auth_key=record.auth_key,
                dc_options=record.dc_options,
                user=record.user,
                update_state=cursor.to_update_state(),
                peers=peers,
                metadata=metadata_with_duplicate_keys(record.metadata, cursor.duplicate_keys, cursor.channel_cursors),
            )

        await self._storage.mutate(persist)

    async def _process_raw_update(self, raw_update: object) -> list[Update]:
        """Detect gaps, recover when needed, apply units and return normalized events.

        Args:
            raw_update: Decoded Telegram update or container to inspect and apply.
        """
        if isinstance(raw_update, types.UpdatesDifferenceTooLong):
            await self._fetch_state()
            return await self._recover_gap()
        if isinstance(
            raw_update, types.UpdatesDifferenceEmpty | types.UpdatesDifference | types.UpdatesDifferenceSlice
        ):
            return await self._apply_difference(raw_update)
        await self._remember_entities(_extract_entity_references(raw_update))
        if isinstance(raw_update, types.UpdatesTooLong):
            return await self._recover_gap()
        events: list[Update] = []
        units = _iter_update_units(raw_update)
        if self._sequence_gap(raw_update):
            events.extend(await self._recover_gap())
        seq_start = _optional_int_attr(raw_update, "seq_start")
        if seq_start is None:
            seq_start = _optional_int_attr(raw_update, "seq")
        for unit in units:
            if isinstance(unit.raw, types.UpdateChannelTooLong):
                recovered = await self._recover_channel_gap(unit.raw.channel_id, initial_pts=unit.raw.pts)
                if recovered is not None:
                    events.extend(recovered)
                continue
            if (
                seq_start
                and seq_start != self._current_cursor().seq + 1
                and getattr(unit.raw, "pts", None) is None
                and getattr(unit.raw, "qts", None) is None
            ):
                continue
            unit_channel_gaps = self._channel_pts_gaps(unit.raw)
            if unit_channel_gaps:
                recovered_all = True
                for channel_id in unit_channel_gaps:
                    recovered = await self._recover_channel_gap(channel_id)
                    if recovered is None:
                        recovered_all = False
                    else:
                        events.extend(recovered)
                if not recovered_all:
                    continue
            elif self._pts_gap(unit.raw) or self._qts_gap(unit.raw):
                events.extend(await self._recover_gap())
            events.extend(self._apply_update_unit(unit, check_gap=True))
        if not seq_start or seq_start == self._current_cursor().seq + 1:
            self._apply_sequence(raw_update)
        return events

    async def _recover_gap(self) -> list[Update]:
        """Recover a global PTS/sequence gap while Telegram returns advancing slices.

        Returns:
            Recovered events ordered by timestamp while preserving ties' original order.

        Raises:
            TypeError: If Telegram returns an unexpected difference type.
            RuntimeError: If an intermediate response fails to advance the update state.
        """
        started = time.perf_counter()
        record_metric("updates.gaps", 1)
        recovered: list[Update] = []
        if self._current_cursor().pts == 0:
            await self._fetch_state()
        rounds = 0
        while True:
            rounds += 1
            cursor = self._current_cursor()
            difference = await self._invoke(
                functions.UpdatesGetDifference(pts=cursor.pts, date=int(cursor.date.timestamp()), qts=cursor.qts)
            )
            if not isinstance(
                difference,
                types.UpdatesDifferenceEmpty
                | types.UpdatesDifference
                | types.UpdatesDifferenceSlice
                | types.UpdatesDifferenceTooLong,
            ):
                raise TypeError("updates.getDifference returned a non-updates.Difference result")
            recovered.extend(await self._apply_difference(difference))
            if not isinstance(difference, types.UpdatesDifferenceSlice | types.UpdatesDifferenceTooLong):
                events = _ordered_events(recovered)
                _emit_update_event(
                    "updates.recover_gap", started, outcome="success", rounds=rounds, emitted=len(events)
                )
                return events
            current = self._current_cursor()
            if (
                current.pts <= cursor.pts
                and current.qts <= cursor.qts
                and current.seq <= cursor.seq
                and current.date <= cursor.date
            ):
                raise RuntimeError("updates.getDifference made no progress")

    async def _recover_channel_gap(self, channel_id: int, *, initial_pts: int | None = None) -> list[Update] | None:
        """Recover one channel PTS gap when a cached access hash permits the RPC.

        Recovery uses the durable channel hash or one learned from the current envelope. Non-final responses must advance the channel cursor.

        Args:
            channel_id: Telegram channel identifier whose PTS gap is recovered.
            initial_pts: Starting PTS from ``updateChannelTooLong`` when no channel cursor is stored.

        Raises:
            TypeError: If Telegram returns an unexpected channel-difference type.
            RuntimeError: If a non-final response fails to advance the channel cursor.
        """
        started = time.perf_counter()
        cursor = self._current_cursor()
        if initial_pts and cursor.channel_cursor(channel_id).pts == 0:
            self._set_cursor(cursor.with_channel_state(channel_id, pts=initial_pts))
        input_channel = await self._input_channel_for_channel(channel_id)
        if input_channel is None:
            _emit_update_event(
                "updates.recover_channel_gap",
                started,
                outcome="error",
                error_type="MissingChannelAccessHash",
                channel_id=channel_id,
            )
            return None
        cursor = self._current_cursor()
        if cursor.channel_cursor(channel_id).pts == 0:
            full = await self._invoke(functions.ChannelsGetFullChannel(channel=input_channel))
            initial_pts = _optional_int_attr(getattr(full, "full_chat", None), "pts")
            if not initial_pts:
                return None
            self._set_cursor(cursor.with_channel_state(channel_id, pts=initial_pts))
        record_metric("updates.channel_gaps", 1)
        recovered: list[Update] = []
        rounds = 0
        while True:
            rounds += 1
            cursor = self._current_cursor().channel_cursor(channel_id)
            difference = await self._invoke(
                functions.UpdatesGetChannelDifference(
                    channel=input_channel, filter=types.ChannelMessagesFilterEmpty(), pts=cursor.pts, limit=100
                )
            )
            if not isinstance(
                difference,
                types.UpdatesChannelDifferenceEmpty
                | types.UpdatesChannelDifference
                | types.UpdatesChannelDifferenceTooLong,
            ):
                raise TypeError("updates.getChannelDifference returned a non-channel difference result")
            recovered.extend(await self._apply_channel_difference(channel_id, difference))
            if getattr(difference, "final", True):
                events = _ordered_events(recovered)
                _emit_update_event(
                    "updates.recover_channel_gap",
                    started,
                    outcome="success",
                    channel_id=channel_id,
                    rounds=rounds,
                    emitted=len(events),
                )
                return events
            if self._current_cursor().channel_cursor(channel_id).pts <= cursor.pts:
                raise RuntimeError("updates.getChannelDifference made no progress")

    async def _apply_difference(self, difference: object) -> list[Update]:
        """Apply a global difference response and update cursor/entity state.

        Args:
            difference: Decoded result of ``updates.getDifference``.
        """
        await self._remember_entities(_extract_entity_references(difference))
        if isinstance(difference, types.UpdatesDifferenceEmpty):
            self._set_cursor(self._current_cursor().with_state(seq=difference.seq, date=difference.date))
            return []
        if isinstance(difference, types.UpdatesDifferenceTooLong):
            await self._fetch_state()
            return []
        if isinstance(difference, types.UpdatesDifference | types.UpdatesDifferenceSlice):
            events: list[Update] = []
            for message in difference.new_messages:
                events.extend(self._apply_update_unit(RawUpdateUnit(raw=message)))
            for message in difference.new_encrypted_messages:
                events.extend(self._apply_update_unit(RawUpdateUnit(raw=message)))
            for update in difference.other_updates:
                if isinstance(update, types.UpdateChannelTooLong):
                    recovered = await self._recover_channel_gap(update.channel_id, initial_pts=update.pts)
                    if recovered is not None:
                        events.extend(recovered)
                else:
                    events.extend(self._apply_update_unit(RawUpdateUnit(raw=update)))
            state = (
                difference.intermediate_state
                if isinstance(difference, types.UpdatesDifferenceSlice)
                else difference.state
            )
            if isinstance(state, types.UpdatesState):
                self._set_cursor(
                    self._current_cursor().with_state(pts=state.pts, qts=state.qts, seq=state.seq, date=state.date)
                )
            return _ordered_events(events)
        return []

    async def _apply_channel_difference(self, channel_id: int, difference: object) -> list[Update]:
        """Apply one channel difference response and update that channel's cursor.

        Args:
            channel_id: Channel whose cursor is updated.
            difference: Decoded result of ``updates.getChannelDifference``.
        """
        await self._remember_entities(_extract_entity_references(difference))
        if isinstance(difference, types.UpdatesChannelDifferenceEmpty):
            self._set_cursor(self._current_cursor().with_channel_state(channel_id, pts=difference.pts))
            return []
        if isinstance(difference, types.UpdatesChannelDifference):
            events: list[Update] = []
            for message in difference.new_messages:
                events.extend(self._apply_update_unit(RawUpdateUnit(raw=message)))
            for update in difference.other_updates:
                events.extend(self._apply_update_unit(RawUpdateUnit(raw=update)))
            self._set_cursor(self._current_cursor().with_channel_state(channel_id, pts=difference.pts))
            return _ordered_events(events)
        if isinstance(difference, types.UpdatesChannelDifferenceTooLong):
            events = [
                event
                for message in difference.messages
                for event in self._apply_update_unit(RawUpdateUnit(raw=message))
            ]
            dialog_pts = _optional_int_attr(difference.dialog, "pts")
            if dialog_pts is None:
                raise TypeError("updates.channelDifferenceTooLong dialog has no PTS")
            self._set_cursor(self._current_cursor().with_channel_state(channel_id, pts=dialog_pts))
            return _ordered_events(events)
        return []

    def _apply_update_unit(self, unit: RawUpdateUnit, *, check_gap: bool = False) -> list[Update]:
        """Drop duplicate/stale units or convert a new unit while advancing cursor state.

        Args:
            unit: Raw update paired with any enclosing-container timestamp.
            check_gap: Reject unresolved live-update gaps, difference contents rely on their enclosing returned state.
        """
        raw = unit.raw
        if isinstance(raw, types.UpdateChannelTooLong):
            return []
        key = _raw_update_key(raw)
        cursor = self._current_cursor()
        pts = _optional_int_attr(raw, "pts")
        pts_count = _optional_int_attr(raw, "pts_count") or 0
        qts = _optional_int_attr(raw, "qts")
        channel_id = _channel_id_from_update(raw)
        comparison_pts = cursor.channel_cursor(channel_id).pts if channel_id is not None else cursor.pts
        if channel_id is not None and comparison_pts == 0 and pts is not None:
            comparison_pts = pts - pts_count
        expected_pts = comparison_pts + pts_count
        if check_gap and ((pts is not None and pts > expected_pts) or (qts is not None and qts > cursor.qts + 1)):
            return []
        if (pts is not None and pts < expected_pts) or (qts is not None and qts <= cursor.qts):
            if key is not None:
                self._duplicates.add(key)
            return []
        duplicate = key is not None and key in self._duplicates
        events = [] if duplicate or isinstance(raw, _RpcResultPts) else _public_updates_from_raw(raw, unit.date)
        if key is not None:
            self._duplicates.add(key)
        date = _raw_date(raw, unit.date) if getattr(raw, "date", None) is not None or unit.date is not None else None
        next_cursor = cursor
        if pts is not None and channel_id is not None and pts > cursor.channel_cursor(channel_id).pts:
            next_cursor = next_cursor.with_channel_state(channel_id, pts=pts, date=date)
        elif pts is not None and channel_id is None and pts > next_cursor.pts:
            next_cursor = next_cursor.with_state(pts=pts, date=date)
        if qts is not None and qts > next_cursor.qts:
            next_cursor = next_cursor.with_state(qts=qts, date=date)
        self._set_cursor(next_cursor)
        return events

    def _pts_gap(self, raw_update: object) -> bool:
        """Return whether non-channel update units skip beyond the expected global PTS.

        Args:
            raw_update: Raw update or container whose non-channel PTS values are inspected.
        """
        cursor = self._current_cursor()
        expected_pts = cursor.pts
        for unit in _iter_update_units(raw_update):
            if _channel_id_from_update(unit.raw) is not None:
                continue
            pts = _optional_int_attr(unit.raw, "pts")
            pts_count = _optional_int_attr(unit.raw, "pts_count") or 0
            if pts is None:
                continue
            if expected_pts == 0:
                if pts > pts_count:
                    return True
                expected_pts = max(expected_pts, pts)
                continue
            if pts > expected_pts + pts_count:
                return True
            if pts > expected_pts:
                expected_pts = pts
        return False

    def _qts_gap(self, raw_update: object) -> bool:
        """Return whether encrypted-update QTS values skip the next expected value.

        Args:
            raw_update: Raw update or container whose QTS values are inspected.
        """
        expected_qts = self._current_cursor().qts
        for unit in _iter_update_units(raw_update):
            qts = _optional_int_attr(unit.raw, "qts")
            if qts is None:
                continue
            if qts > expected_qts + 1:
                return True
            if qts > expected_qts:
                expected_qts = qts
        return False

    def _channel_pts_gaps(self, raw_update: object) -> tuple[int, ...]:
        """Return unique channel IDs whose update units skip their expected PTS.

        Args:
            raw_update: Raw update or container whose channel PTS values are inspected.
        """
        gaps: list[int] = []
        expected_by_channel: dict[int, int] = {}
        for unit in _iter_update_units(raw_update):
            if isinstance(unit.raw, types.UpdateChannelTooLong):
                continue
            channel_id = _channel_id_from_update(unit.raw)
            if channel_id is None:
                continue
            pts = _optional_int_attr(unit.raw, "pts")
            pts_count = _optional_int_attr(unit.raw, "pts_count") or 0
            if pts is None:
                continue
            expected_pts = expected_by_channel.get(channel_id, self._current_cursor().channel_cursor(channel_id).pts)
            if expected_pts == 0:
                expected_by_channel[channel_id] = pts
                continue
            if pts > expected_pts + pts_count:
                gaps.append(channel_id)
            if pts > expected_pts:
                expected_by_channel[channel_id] = pts
        return tuple(dict.fromkeys(gaps))

    def _sequence_gap(self, raw_update: object) -> bool:
        """Return whether a container sequence starts after the current global sequence.

        Args:
            raw_update: Raw update container whose sequence fields are inspected.
        """
        seq = _optional_int_attr(raw_update, "seq")
        if seq is None:
            return False
        seq_start = getattr(raw_update, "seq_start", seq)
        cursor = self._current_cursor()
        return seq_start > cursor.seq + 1

    def _apply_sequence(self, raw_update: object) -> None:
        """Advance global sequence state when the raw container carries a newer value.

        Args:
            raw_update: Raw update container supplying optional sequence/date fields.
        """
        seq = _optional_int_attr(raw_update, "seq")
        if seq is None:
            return
        cursor = self._current_cursor()
        if seq > cursor.seq:
            self._set_cursor(cursor.with_state(seq=seq, date=_raw_date(raw_update, None)))

    async def _remember_entities(self, entities: Iterable[EntityReference]) -> None:
        """Retain raw observations and their durable baselines separately from the recovery cursor

        Args:
            entities: Entity references extracted from raw update data.
        """
        collected = tuple(entities)
        if not collected:
            return
        record = load_session_record(await self._storage.load(), self._config.dc_id)
        current_peers = {(peer.kind, peer.id): peer for peer in record.peers}
        for entity in collected:
            baseline = current_peers.get((entity.kind, entity.id))
            if baseline is None and entity.kind in {"user", "self"}:
                baseline = current_peers.get(("self" if entity.kind == "user" else "user", entity.id))
            self._pending_entities.append((entity, baseline))
        self._set_cursor(self._current_cursor().with_entities(collected))

    async def _offer_queue(self, queue: asyncio.Queue[Any], item: Any) -> bool:
        """Put an item according to the configured bounded-queue overflow policy.

        Returns:
            ``True`` when the queue accepted the item and ``False`` for ``drop_newest``.

        Raises:
            asyncio.QueueFull: If the queue is full and policy is ``"raise"``.

        Args:
            queue: Raw or public bounded queue receiving the item.
            item: Update object to enqueue under the configured overflow policy.
        """
        try:
            queue.put_nowait(item)
            record_metric("updates.queue_depth", queue.qsize(), attributes={"max_size": queue.maxsize})
            return True
        except asyncio.QueueFull:
            policy = self._config.update_queue_overflow
            if policy == "wait":
                await queue.put(item)
                return True
            if policy == "drop_newest":
                record_metric(
                    "updates.queue_dropped", 1, attributes={"policy": policy, "item_type": type(item).__name__}
                )
                return False
            if policy == "drop_oldest":
                with suppress(asyncio.QueueEmpty):
                    queue.get_nowait()
                queue.put_nowait(item)
                record_metric(
                    "updates.queue_dropped", 1, attributes={"policy": policy, "item_type": type(item).__name__}
                )
                return True
            raise

    async def _dispatch_handlers(self, update: Update) -> None:
        """Run every matching registered handler sequentially, awaiting awaitable results.

        Args:
            update: Public update passed to handlers whose registered type matches it.
        """
        for update_type, handlers in self._handlers.items():
            if isinstance(update, update_type):
                for handler in handlers:
                    try:
                        result = handler(update)
                        if result is not None:
                            await result
                    except Exception as exc:
                        if asyncio.current_task() is not self._task or self._config.update_queue_overflow == "raise":
                            raise
                        _LOGGER.error("Update handler failed: %s", type(exc).__name__)
                        record_metric("updates.handler_errors", 1, attributes={"error_type": type(exc).__name__})

    def _current_cursor(self) -> UpdateCursor:
        """Return loaded cursor state or fail when a caller bypasses initialization.

        Raises:
            RuntimeError: If state has not been loaded from session storage.
        """
        if self._cursor is None:
            raise RuntimeError("update state has not been loaded")
        return self._cursor

    def _set_cursor(self, cursor: UpdateCursor) -> None:
        """Replace the working cursor while processing a transaction.

        Args:
            cursor: Replacement cursor state before duplicate keys are synchronized.
        """
        self._cursor = cursor

    async def _input_channel_for_channel(self, channel_id: int) -> types.InputChannel | None:
        """Look up the channel hash in the current envelope and the latest durable peer cache.

        Args:
            channel_id: Telegram channel identifier to convert for recovery RPCs.
        """
        for entity, _ in reversed(self._pending_entities):
            if entity.kind == "channel" and entity.id == channel_id and entity.access_hash is not None:
                return types.InputChannel(channel_id=channel_id, access_hash=entity.access_hash)
        record = load_session_record(await self._storage.load(), self._config.dc_id)
        for peer in record.peers:
            if peer.kind == "channel" and peer.id == channel_id and peer.access_hash is not None:
                return types.InputChannel(channel_id=channel_id, access_hash=peer.access_hash)
        return None


def _merge_observed_peers(
    existing: tuple[PeerCacheEntry, ...], observations: tuple[tuple[EntityReference, PeerCacheEntry | None], ...]
) -> tuple[PeerCacheEntry, ...]:
    """Merge transaction observations in order against one durable snapshot

    Args:
        existing: Current durable peers at mutation entry.
        observations: Ordered raw entities paired with their admission-time peer baselines.
    """
    snapshot = {(peer.kind, peer.id): peer for peer in existing}
    merged = dict(snapshot)
    for entity, baseline in observations:
        if entity.kind == "user" and ("self", entity.id) in merged:
            entity = replace(entity, kind="self")
        key = (entity.kind, entity.id)
        current = snapshot.get(key) or (snapshot.get(("user", entity.id)) if entity.kind == "self" else None)
        if current != baseline and current is None:
            continue
        incoming = entity.to_peer_cache_entry()
        if not entity.complete:
            incoming = replace(incoming, raw={**(incoming.raw or {}), "_miniproto_complete": False})
        previous = merged.get(key) or (merged.get(("user", entity.id)) if entity.kind == "self" else None)
        if previous is not None and current != baseline and incoming.updated_at < previous.updated_at:
            # Reconcile fields changed during this transaction against the admission baseline below
            incoming = replace(incoming, updated_at=previous.updated_at)
        candidate = incoming if previous is None else merge_peer_entry(previous, incoming)
        if current != baseline:
            assert current is not None
            candidate = _retain_newer_peer_fields(candidate, baseline, current)
        if entity.kind == "self":
            merged.pop(("user", entity.id), None)
        merged[key] = candidate
    return tuple(merged.values())


def _retain_newer_peer_fields(
    candidate: PeerCacheEntry, baseline: PeerCacheEntry | None, current: PeerCacheEntry
) -> PeerCacheEntry:
    """Retain newer fields without discarding unrelated pending alias removals

    Args:
        candidate: Result of applying the pending observation to earlier transaction observations.
        baseline: Durable peer snapshot captured at admission, or ``None`` before the peer's first insertion.
        current: Current durable peer at mutation entry, excluding this transaction's changes.
    """
    baseline_revision = 0 if baseline is None else _full_observation_revision(baseline)
    if _full_observation_revision(current) != baseline_revision:
        return current
    if baseline is None:
        baseline = PeerCacheEntry(id=current.id, kind=current.kind, username_observed_at={})
    baseline_raw = dict(baseline.raw or {})
    current_raw = dict(current.raw or {})
    raw = dict(candidate.raw or {})
    baseline_aliases = set(peer_usernames(baseline.username, baseline.raw))
    current_aliases = peer_usernames(current.username, current.raw)
    baseline_times = baseline.username_observed_at or {}
    current_times = current.username_observed_at or {}
    protected_aliases = {
        alias
        for alias in baseline_aliases | set(current_aliases)
        if (alias in baseline_aliases, baseline_times.get(alias))
        != (alias in current_aliases, current_times.get(alias))
    }
    current_primary = normalize_username(current.username or "")
    if current.username != baseline.username and current_primary is not None:
        protected_aliases.add(current_primary)
    aliases = [alias for alias in peer_usernames(candidate.username, candidate.raw) if alias not in protected_aliases]
    observed = {
        alias: timestamp
        for alias, timestamp in (candidate.username_observed_at or {}).items()
        if alias not in protected_aliases
    }
    for alias in current_aliases:
        if alias in protected_aliases:
            aliases.append(alias)
            if alias in current_times:
                observed[alias] = current_times[alias]
    username = (
        current.username
        if current.username != baseline.username or current_primary in protected_aliases
        else candidate.username
    )
    if normalize_username(username or "") not in aliases:
        username = None
    raw["usernames"] = aliases

    # Name fields are one display value, a newer raw name must also supersede an older projected title
    name_fields = {"title", "first_name", "last_name"}
    changed_names = {key for key in name_fields if baseline_raw.get(key) != current_raw.get(key)}
    for key in (baseline_raw.keys() | current_raw.keys()) - {"usernames", "_miniproto_complete"}:
        if baseline_raw.get(key) != current_raw.get(key):
            raw.pop(key, None)
            if key in current_raw:
                raw[key] = current_raw[key]
    if changed_names:
        for key in name_fields:
            raw.pop(key, None)
            if key in current_raw and (
                key != "title" or key in changed_names or not changed_names & {"first_name", "last_name"}
            ):
                raw[key] = current_raw[key]
    return replace(
        candidate,
        username=username,
        phone=current.phone if current.phone != baseline.phone else candidate.phone,
        access_hash=current.access_hash if current.access_hash != baseline.access_hash else candidate.access_hash,
        updated_at=current.updated_at,
        raw=raw,
        username_observed_at=observed,
    )


def _iter_update_units(raw_update: object) -> tuple[RawUpdateUnit, ...]:
    """Expand short and container update envelopes into timestamp-associated units.

    Args:
        raw_update: Decoded Telegram update or envelope to expand.
    """
    if isinstance(raw_update, types.UpdateShort):
        return (RawUpdateUnit(raw=raw_update.update, date=raw_update.date),)
    if isinstance(raw_update, types.Updates | types.UpdatesCombined):
        return tuple(RawUpdateUnit(raw=update, date=raw_update.date) for update in raw_update.updates)
    if isinstance(raw_update, types.UpdateShortMessage | types.UpdateShortChatMessage | types.UpdateShortSentMessage):
        return (RawUpdateUnit(raw=raw_update, date=raw_update.date),)
    return (RawUpdateUnit(raw=raw_update),)


def _public_updates_from_raw(raw: object, fallback_date: object | None = None) -> list[Update]:
    """Convert supported raw updates to normalized public updates, preserving raw payloads.

    Args:
        raw: Decoded Telegram update/message to convert.
        fallback_date: Enclosing timestamp used when ``raw`` carries no date.
    """
    date = _raw_date(raw, fallback_date)
    if isinstance(raw, types.UpdateShortMessage):
        peer = Peer(id=raw.user_id, kind="user")
        message = Message(
            id=raw.id, peer=peer, text=raw.message, date=date, entities=tuple(raw.entities or ()), raw=raw
        )
        return [NewMessage(date=date, raw=raw, message=message, metadata=_metadata(raw))]
    if isinstance(raw, types.UpdateShortChatMessage):
        peer = Peer(id=raw.chat_id, kind="chat")
        message = Message(
            id=raw.id, peer=peer, text=raw.message, date=date, entities=tuple(raw.entities or ()), raw=raw
        )
        return [NewMessage(date=date, raw=raw, message=message, metadata=_metadata(raw, from_id=raw.from_id))]
    if isinstance(raw, types.UpdateNewMessage | types.UpdateNewChannelMessage):
        return _public_updates_from_message(raw.message, raw)
    if isinstance(raw, types.Message):
        return _public_updates_from_message(raw, raw)
    return [Update(date=date, raw=raw)]


def _public_updates_from_message(raw_message: object, raw_update: object) -> list[Update]:
    """Convert a raw message to ``NewMessage`` or retain an opaque update fallback.

    Args:
        raw_message: Candidate decoded Telegram message.
        raw_update: Outer raw update retained by the public event.
    """
    if not isinstance(raw_message, types.Message):
        return [Update(date=_raw_date(raw_update, None), raw=raw_update)]
    date = _raw_date(raw_message, None)
    peer = _peer_from_raw_peer(raw_message.peer_id)
    from miniproto.messages import message_from_raw

    message = message_from_raw(raw_message, fallback_peer=peer)
    return [NewMessage(date=date, raw=raw_update, message=message, metadata=_metadata(raw_update))]


def _peer_from_raw_peer(raw_peer: object) -> Peer:
    """Normalize a raw peer variant, falling back to a self peer for unknown shapes.

    Args:
        raw_peer: Decoded raw peer variant from a Telegram message.
    """
    if isinstance(raw_peer, types.PeerUser):
        return Peer(id=raw_peer.user_id, kind="user")
    if isinstance(raw_peer, types.PeerChat):
        return Peer(id=raw_peer.chat_id, kind="chat")
    if isinstance(raw_peer, types.PeerChannel):
        return Peer(id=raw_peer.channel_id, kind="channel")
    return Peer(id=0, kind="self")


def _channel_id_from_update(raw: object) -> int | None:
    """Extract a channel ID from direct update data or a nested message peer.

    Args:
        raw: Raw update or message whose channel fields are inspected.
    """
    direct_channel_id = getattr(raw, "channel_id", None)
    if isinstance(direct_channel_id, int):
        return direct_channel_id
    peer_id = getattr(raw, "peer_id", None)
    if peer_id is None:
        peer_id = getattr(getattr(raw, "message", None), "peer_id", None)
    if isinstance(peer_id, types.PeerChannel):
        return peer_id.channel_id
    return None


def _extract_entity_references(raw: object) -> tuple[EntityReference, ...]:
    """Collect users and chats carried by raw update/difference containers recursively.

    Args:
        raw: Raw update or difference container carrying users/chats and nested updates.
    """
    entities: list[EntityReference] = []
    for user in _iter_attr_tuple(raw, "users"):
        if isinstance(user, types.User):
            entities.append(
                EntityReference(
                    id=user.id,
                    kind="self" if user.self_ else "user",
                    access_hash=None if user.min else user.access_hash,
                    username=user.username,
                    usernames=tuple(username.username for username in user.usernames or () if username.active),
                    phone=user.phone,
                    title=" ".join(part for part in (user.first_name, user.last_name) if part) or None,
                    complete=not user.min,
                )
            )
    for chat in _iter_attr_tuple(raw, "chats"):
        if isinstance(chat, types.Chat):
            entities.append(EntityReference(id=chat.id, kind="chat", title=chat.title, complete=True))
        elif isinstance(chat, types.Channel):
            entities.append(
                EntityReference(
                    id=chat.id,
                    kind="channel",
                    access_hash=None if chat.min else chat.access_hash,
                    username=chat.username,
                    usernames=tuple(username.username for username in chat.usernames or () if username.active),
                    title=chat.title,
                    complete=not chat.min,
                )
            )
    if isinstance(raw, types.UpdatesDifference | types.UpdatesDifferenceSlice | types.UpdatesChannelDifference):
        for update in raw.other_updates:
            entities.extend(_extract_entity_references(update))
    if isinstance(raw, types.Updates | types.UpdatesCombined):
        for update in raw.updates:
            entities.extend(_extract_entity_references(update))
    return tuple(entities)


def _iter_attr_tuple(raw: object, attr: str) -> tuple[object, ...]:
    """Return a tuple view of a raw object's list or tuple attribute.

    Args:
        raw: Object carrying the optional collection attribute.
        attr: Attribute name expected to hold a list or tuple.
    """
    value = getattr(raw, attr, ())
    if isinstance(value, tuple):
        return cast("tuple[object, ...]", value)
    if isinstance(value, list):
        return tuple(value)
    return ()


def _raw_date(raw: object, fallback: object | None) -> Any:
    """Extract and coerce a raw object's date, using ``fallback`` when absent.

    Args:
        raw: Raw object whose optional ``date`` attribute is read.
        fallback: Date-like value used when the raw object omits ``date``.
    """
    value = getattr(raw, "date", fallback)
    return coerce_update_datetime(cast("Any", value))


def _metadata(raw: object, **extra: object) -> dict[str, object]:
    """Build public update metadata with raw type plus caller-supplied fields.

    Args:
        raw: Raw Telegram object whose type name is recorded.
        **extra: Additional metadata fields to merge after the raw type.
    """
    values: dict[str, object] = {"raw_type": type(raw).__name__}
    values.update(extra)
    return values


def _ordered_events(events: Iterable[Update]) -> list[Update]:
    """Sort events by timestamp while preserving input order for equal timestamps.

    Args:
        events: Public updates to order by their datetime values.
    """
    return [event for _, event in sorted(enumerate(events), key=lambda item: (item[1].date, item[0]))]


def _raw_update_key(raw: object) -> str | None:
    """Build a best-effort duplicate key from raw type and selected identity fields.

    Args:
        raw: Raw Telegram update/message from which identity attributes are read.
    """
    encrypted = raw.message if isinstance(raw, types.UpdateNewEncryptedMessage) else raw
    if isinstance(encrypted, types.EncryptedMessage | types.EncryptedMessageService):
        return f"encrypted|{encrypted.chat_id}|{encrypted.random_id}"
    if isinstance(raw, types.UpdateShortMessage):
        return f"message|user:{raw.user_id}|{raw.id}"
    if isinstance(raw, types.UpdateShortChatMessage):
        return f"message|chat:{raw.chat_id}|{raw.id}"
    message = raw.message if isinstance(raw, types.UpdateNewMessage | types.UpdateNewChannelMessage) else raw
    if isinstance(message, types.Message):
        peer = _peer_from_raw_peer(message.peer_id)
        return f"message|{peer.kind}:{peer.id}|{message.id}"
    if getattr(raw, "pts", None) is not None and (_optional_int_attr(raw, "pts_count") or 0) == 0:
        # PTS does not identify zero-count events, retain their complete payload identity
        if isinstance(raw, TLObject):
            return f"{type(raw).__name__}|payload:{sha256(raw.serialize()).hexdigest()}"
        return None
    parts = [type(raw).__name__]
    for attr in ("pts", "qts", "seq", "date", "id"):
        value = getattr(raw, attr, None)
        if isinstance(value, int | str):
            parts.append(f"{attr}:{value}")
    nested_message = getattr(raw, "message", None)
    if not isinstance(nested_message, str):
        nested_id = getattr(nested_message, "id", None)
        if isinstance(nested_id, int):
            parts.append(f"message:{nested_id}")
    if len(parts) == 1:
        return None
    channel_id = _channel_id_from_update(raw)
    if channel_id is not None:
        parts.append(f"channel:{channel_id}")
    return "|".join(parts)


def _optional_int_attr(raw: object, attr: str) -> int | None:
    """Return an attribute coerced to ``int`` or ``None`` when it is absent.

    Args:
        raw: Object carrying the optional scalar attribute.
        attr: Attribute name to read and coerce.
    """
    value = getattr(raw, attr, None)
    if value is None:
        return None
    return int(value)


def _emit_update_event(event: str, started: float, *, outcome: str, **fields: object) -> None:
    """Emit structured update timing telemetry and an outcome-dependent log event.

    Args:
        event: Stable update event name used for telemetry.
        started: Monotonic start timestamp used to calculate milliseconds elapsed.
        outcome: Operation outcome used for log severity and metric attributes.
        **fields: Additional non-secret structured telemetry fields.
    """
    duration_ms = (time.perf_counter() - started) * 1000
    record_metric(f"{event}.duration", duration_ms, unit="ms", attributes={"outcome": outcome})
    emit_event(
        _LOGGER,
        logging.ERROR if outcome == "error" else logging.DEBUG,
        event,
        outcome=outcome,
        duration_ms=duration_ms,
        **fields,
    )
