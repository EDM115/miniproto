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
from datetime import datetime
from hashlib import sha256
from operator import attrgetter
from typing import Any, TypeVar, cast, overload

from miniproto.config import ClientConfig
from miniproto.config import UpdateQueueOverflowPolicy as UpdateQueueOverflowPolicy
from miniproto.errors import (
    ClientDisconnected,
    FloodWait,
    InternalServerError,
    NotFound,
    RequestTimeout,
    RpcError,
    RpcTimeout,
)
from miniproto.invoke import _innermost_request, load_session_record
from miniproto.observability import emit_event, get_logger, get_metrics_sink, record_metric
from miniproto.peers import (
    _entries_from_raw,
    _identity_updated_from_entries,
    _peer_with_context,
    _raw_peer_key,
    input_channel_from_peer,
)
from miniproto.raw import functions, types
from miniproto.raw.base import TLObject
from miniproto.session.cache import _CachedSessionStorage, _load_without_peers
from miniproto.session.models import AuthKey, PeerCacheEntry, SessionRecord, UserIdentity
from miniproto.session.peer_aliases import normalize_username, peer_usernames
from miniproto.session.peer_merge import PeerKey, _full_observation_revision, merge_peer_entry
from miniproto.session.storage import EncryptedSQLiteSessionStorage, InMemorySessionStorage, SessionStorage
from miniproto.types import Message, NewMessage, Peer, Update
from miniproto.updates.state import (
    ChannelUpdateCursor,
    DuplicateTracker,
    UpdateCursor,
    coerce_update_datetime,
    entity_reference_from_peer,
    metadata_with_duplicate_keys,
)

UpdateT = TypeVar("UpdateT", bound=Update)
UpdateHandler = Callable[[UpdateT], Awaitable[None] | None]
UpdateInvoker = Callable[[object], Awaitable[object]]
_LOGGER = get_logger("updates")
_INITIAL_RECOVERY_RETRY_DELAY = 1.0
_UPDATE_SILENCE_SECONDS = 15 * 60
_RETRY_READY = object()
_INVALID_CURSOR_ERRORS = frozenset({"PERSISTENT_TIMESTAMP_INVALID", "PERSISTENT_TIMESTAMP_EMPTY"})
_RPC_UPDATE_RESULTS = frozenset(
    {
        "Updates",
        "payments.PaymentResult",
        "messages.InvitedUsers",
        "messages.ChatInviteJoinResult",
        "messages.AffectedMessages",
        "messages.AffectedHistory",
        "messages.AffectedFoundMessages",
        "messages.Dialogs",
        "messages.PeerDialogs",
        "messages.ChatFull",
        "messages.Messages",
        "messages.ForumTopics",
    }
)
_INACCESSIBLE_CHANNEL_ERRORS = frozenset(
    {
        "CHANNEL_INVALID",
        "CHANNEL_PRIVATE",
        "CHANNEL_PUBLIC_GROUP_NA",
        "USER_BANNED_IN_CHANNEL",
        "FROZEN_PARTICIPANT_MISSING",
        "FROM_MESSAGE_BOT_DISABLED",
        "MSG_ID_INVALID",
    }
)
_DISPATCHING_EVENTS: ContextVar[deque[Update] | None] = ContextVar("miniproto_dispatching_events", default=None)
_LOGGED_OUT_TYPES = (
    types.UpdateLoginToken,
    types.UpdateSentPhoneCode,
    types.UpdateDcOptions,
    types.UpdateConfig,
    types.UpdateLangPack,
    types.UpdateLangPackTooLong,
)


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
class _LoggedOutUpdates:
    """Allowed pre-login notifications stripped of all account state and peer data.

    Attributes:
        units: Allowed notifications with their original enclosing timestamps.
    """

    units: tuple[RawUpdateUnit, ...]


def filter_logged_out_updates(raw_update: object) -> object | None:
    """Keep only notifications Telegram permits over an encrypted, logged-out connection.

    Args:
        raw_update: Decoded update or container from the encrypted connection.

    Returns:
        An opaque batch for the update manager, or ``None`` if there is nothing to dispatch.
    """
    allowed = tuple(unit for unit in _iter_update_units(raw_update) if isinstance(unit.raw, _LOGGED_OUT_TYPES))
    return _LoggedOutUpdates(allowed) if allowed else None


@dataclass(frozen=True, slots=True)
class _RpcResultPts:
    """Counters returned by a local write, associated with its destination message box.

    Attributes:
        pts: Counter after the server applied the request.
        pts_count: Number of events covered by the result.
        channel_id: Destination channel ID or None for the common message box.
        date: Server timestamp if present on the RPC result.
        short_sent: Enclosing plain send and its returned media for post-commit observation.
    """

    pts: int
    pts_count: int
    channel_id: int | None
    date: object | None
    short_sent: tuple[object, types.UpdateShortSentMessage] | None = None


@dataclass(slots=True)
class _ChannelSnapshots:
    """Initial channel states returned by a dialog, full channel or history query.

    Attributes:
        result: Decoded response carrying the associated users and chats.
        states: Channel IDs and reported PTS values available for initialization.
        peers_observed: Whether the update transaction included this response's peer vectors.
    """

    result: object
    states: tuple[tuple[int, int], ...]
    peers_observed: bool = False


@dataclass(slots=True)
class _CommittedEvents:
    """Events whose RPC response has already committed its update state.

    Attributes:
        events: Normalized events awaiting delivery to consumers.
    """

    events: list[Update]


@dataclass(slots=True)
class _PeerBaseline:
    """Durable peer observations shared by updates in one transaction.

    Attributes:
        revision: Storage revision for which the observations remain valid.
        entries: Peers already loaded at this revision.
        missing: Confirmed absent identities, or None when every stored peer was read.
    """

    revision: int
    entries: dict[PeerKey, PeerCacheEntry]
    missing: set[PeerKey] | None


@dataclass(slots=True)
class _CommitProgress:
    """Track the durable prefix when a recovery needs more than one RPC.

    Attributes:
        generation: Login owning this batch, checked again when storage runs the mutation.
        baseline: Last durable cursor to restore on failure.
        events: Normalized events accumulated during this batch.
        item: Index of the raw input currently being processed.
        saved_item: Input being processed when the last intermediate page committed.
        saved_events: Number of events backed by that committed intermediate state.
    """

    generation: int
    baseline: UpdateCursor
    events: list[Update]
    item: int = 0
    saved_item: int | None = None
    saved_events: int = 0


class _InterruptedRecovery(Exception):
    """Preserve already committed events and resume only the unfinished part of a batch"""

    def __init__(self, error: Exception, progress: _CommitProgress) -> None:
        """Retain the failure and the already committed part of an unfinished update batch.

        Args:
            error: Failed recovery RPC or cursor mutation.
            progress: Batch state at the last successful intermediate commit.
        """
        super().__init__(type(error).__name__)
        self.error = error
        self.events = progress.events[: progress.saved_events]
        self.item = progress.saved_item or 0


class _StoredLoginChanged(ClientDisconnected):
    """A competing session write replaced the login before the update transaction could commit"""


class UpdateManager:
    """Process Telegram updates into public events while persisting recovery state.

    Args:
        config: Client configuration defining queue capacities, overflow policy and duplicate-window size.
        storage: Session storage used to load and atomically persist update cursors and discovered entities.
        invoke: Async raw-RPC invoker used for ``updates.getState`` and difference recovery.

    Attributes:
        on_config_change: Optional synchronous client hook for accepted ``updateConfig`` and ``updateDcOptions`` notifications.
        on_business_connection: Optional synchronous client hook receiving each committed bot business connection in update order.
        on_raw_update: Optional synchronous client hook receiving a decoded event payload before delivery to subscribers.
        on_delivery_report: Optional synchronous client hook for Telegram Gateway delivery reports. It receives a raw destination peer and the tuple of newly received message IDs to report for that peer. The client schedules the RPC outside the update lock.

    Lifecycle:
        ``start`` restores state and launches a raw-update drainer. ``stop`` cancels that drainer and leaves the public queue open. A waiting ``iter_updates`` consumer stays blocked until cancellation or a future event.

    Persistence:
        Raw processing serializes cursor, entity and duplicate changes under a state lock, then persists them before queueing public events or calling handlers. Multi-page recovery saves intermediate cursors before requesting the next page. If a later page fails, already committed events remain eligible for delivery. Delivery can fail after persistence, so cursor state cannot prove that an application handled an update.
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
        self.on_config_change: Callable[[object], None] | None = None
        self.on_business_connection: Callable[[object], None] | None = None
        self.on_raw_update: Callable[[object], None] | None = None
        self._observe_chats: Callable[[tuple[object, ...]], None] | None = None
        self._observe_short_sent: Callable[[object, types.UpdateShortSentMessage, int | None], None] | None = None
        self._prepare_message: Callable[[Message], Message] | None = None
        self.on_delivery_report: Callable[[object, tuple[int, ...]], None] | None = None
        self._updates: asyncio.Queue[Update] = asyncio.Queue(maxsize=config.update_queue_size)
        self._raw_updates: asyncio.Queue[object] = asyncio.Queue(maxsize=config.update_queue_size)
        self._handlers: dict[type[Update], list[UpdateHandler[Any]]] = {}
        self._iterator_count = 0
        self._task: asyncio.Task[None] | None = None
        self._difference_needed = False
        self._difference_timer: asyncio.TimerHandle | None = None
        self._deferred: deque[object] = deque(maxlen=config.update_queue_size)
        self._deferred_difference = False
        self._silence_timer: asyncio.TimerHandle | None = None
        self._last_update_time = 0.0
        self._difference_retry_delay = _INITIAL_RECOVERY_RETRY_DELAY
        self._dispatching_events: deque[Update] | None = None
        self._state_lock = asyncio.Lock()
        self._login_generation = 0
        self._blocked_puts: set[asyncio.Task[None]] = set()
        self._cursor: UpdateCursor | None = None
        self._channels: dict[int, ChannelUpdateCursor] = {}
        self._changed_channels: set[int] = set()
        self._account: UserIdentity | None = None
        self._auth_key: AuthKey | None = None
        self._unbound_key = False
        self._peer_probe: object | None = None
        self._duplicates = DuplicateTracker(max_size=config.update_duplicate_window)
        self._pending_entities: list[tuple[PeerCacheEntry, PeerCacheEntry | None]] = []
        self._pending_notifications: list[object] = []
        self._delivery_reports: dict[PeerKey, tuple[object, list[int]]] = {}
        self._batch_peers: _PeerBaseline | None = None
        self._known_peers: tuple[int, set[PeerKey]] | None = None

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
            if self._silence_timer is not None:
                self._silence_timer.cancel()
            loop = asyncio.get_running_loop()
            self._last_update_time = loop.time()
            self._silence_timer = loop.call_later(_UPDATE_SILENCE_SECONDS, self._check_update_silence)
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
        self._deferred.clear()
        self._deferred_difference = False
        if self._silence_timer is not None:
            self._silence_timer.cancel()
            self._silence_timer = None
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
            self._invalidate_login()

    def _invalidate_login(self) -> None:
        """Forget a revoked or replaced login, including in-flight recovery, while retaining subscribers.

        A recovery RPC can itself cause invalidation while the state lock is held. The caller separately clears the durable account state in the authorization transaction.
        """
        self._login_generation += 1
        self._cursor = None
        self._channels.clear()
        self._changed_channels.clear()
        self._account = None
        self._auth_key = None
        self._unbound_key = True
        self._difference_needed = False
        self._cancel_difference_retry()
        self._deferred.clear()
        self._deferred_difference = False
        self._difference_retry_delay = _INITIAL_RECOVERY_RETRY_DELAY
        self._duplicates = DuplicateTracker(max_size=self._config.update_duplicate_window)
        self._pending_entities.clear()
        self._pending_notifications.clear()
        self._delivery_reports.clear()
        self._batch_peers = None
        self._known_peers = None
        if self._dispatching_events is not None:
            self._dispatching_events.clear()
        for put in self._blocked_puts:
            put.cancel()
        self._blocked_puts.clear()
        while not self._raw_updates.empty():
            self._raw_updates.get_nowait()
        while not self._updates.empty():
            self._updates.get_nowait()

    def _check_login(self, generation: int) -> None:
        """Reject stale state when a login changes across an asynchronous boundary.

        Args:
            generation: Login active at the start of the operation.
        """
        if generation != self._login_generation:
            raise ClientDisconnected("login changed while synchronizing updates")

    def _check_stored_login(self, record: SessionRecord) -> None:
        """Check storage as well as local invalidation, including writes from another session handle.

        Args:
            record: Session currently visible to the peer lookup or atomic update mutation.
        """
        if self._account is not None and (record.user is None or self._account.id != record.user.id):
            raise _StoredLoginChanged("account changed while synchronizing updates")
        # A home DC migration can legitimately replace the DC-bound key for the same account
        if self._auth_key is not None and (
            record.auth_key is None
            or (record.auth_key.dc_id == self._auth_key.dc_id and record.auth_key.key != self._auth_key.key)
        ):
            raise _StoredLoginChanged("authorization changed while synchronizing updates")

    async def _invoke_recovery(self, request: object) -> object:
        """Discard recovery results and errors belonging to a replaced account.

        Args:
            request: Update state, difference or peer information query.
        """
        generation = self._login_generation
        try:
            result = await self._invoke(request)
        except Exception:
            self._check_login(generation)
            raise
        self._check_login(generation)
        return result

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
        self._last_update_time = asyncio.get_running_loop().time()
        await self._offer_queue(self._raw_updates, raw_update)

    def _check_update_silence(self) -> None:
        """Recover after fifteen minutes without updates, independent of successful keepalive pings"""
        self._silence_timer = None
        if self._task is None or self._task.done():
            return
        loop = asyncio.get_running_loop()
        now = loop.time()
        remaining = self._last_update_time + _UPDATE_SILENCE_SECONDS - now
        if remaining <= 0:
            if self._difference_timer is None:
                self._request_difference()
            self._last_update_time = now
            remaining = _UPDATE_SILENCE_SECONDS
        self._silence_timer = loop.call_later(remaining, self._check_update_silence)

    def _request_difference(self) -> None:
        """Coalesce recovery signals without blocking the shared RPC reader"""
        if self._deferred_difference or self._unbound_key:
            return
        if self._cursor is not None and self._cursor.pts and self._task is not None:
            self._difference_needed = True
            if self._raw_updates.empty():
                self._raw_updates.put_nowait(types.UpdatesTooLong())

    def _cancel_difference_retry(self) -> None:
        """Cancel the pending retry timer without dropping queued updates"""
        if self._difference_timer is not None:
            self._difference_timer.cancel()
            self._difference_timer = None

    def _retry_difference_later(self, item: object, error: Exception | None = None) -> bool:
        """Retry the original gap in its own mailbox, retaining bounded work during outages.

        Args:
            item: Uncommitted update or recovery signal.
            error: Failure raised while fetching pending updates, or no error for a lagging response.
        """
        if self._task is None or self._task.done():
            return False
        if (
            error is not None
            and not isinstance(
                error, OSError | ClientDisconnected | RequestTimeout | RpcTimeout | InternalServerError | FloodWait
            )
            and not (
                isinstance(error, RpcError)
                and (error.code == 500 or error.rpc_error_name == "PERSISTENT_TIMESTAMP_OUTDATED")
            )
        ):
            return False
        if isinstance(item, types.UpdatesTooLong):
            self._deferred_difference = True
        else:
            if len(self._deferred) == self._deferred.maxlen:
                # Fallback to a common difference when even the retry backlog overflows
                self._deferred_difference = True
            self._deferred.append(item)
        delay = (
            max(self._difference_retry_delay, error.seconds)
            if isinstance(error, FloodWait)
            else self._difference_retry_delay
        )
        loop = asyncio.get_running_loop()
        if self._difference_timer is not None and (
            not isinstance(error, FloodWait) or self._difference_timer.when() >= loop.time() + error.seconds
        ):
            return True
        self._cancel_difference_retry()
        self._difference_timer = loop.call_later(delay, self._retry_ready)
        self._difference_retry_delay = min(60.0, self._difference_retry_delay * 2)
        return True

    def _retry_ready(self) -> None:
        """Wake a waiting drainer without competing for capacity on a full queue"""
        self._difference_timer = None
        if self._task is not None and not self._task.done() and self._raw_updates.empty():
            self._raw_updates.put_nowait(_RETRY_READY)

    async def _feed_rpc_result(self, request: object, result: object, *, plain_request: bool = True) -> bool:
        """Apply RPC-returned counters before returning a successful result to the caller.

        Args:
            request: Originating RPC, used to identify a channel-specific counter.
            result: Decoded Telegram response.
            plain_request: Whether the original call was made outside an invocation wrapper.

        Returns:
            Whether the caller should skip separate peer discovery because the reply belongs to update processing.
        """
        # Most RPCs carry no counters, avoid loading the lazy constructors just to rule them out
        family = getattr(type(result), "RESULT_TYPE", None)
        if not isinstance(family, str) or family not in _RPC_UPDATE_RESULTS:
            return False
        if self._peer_probe is not None and request is self._peer_probe:
            # The enclosing recovery owns these peers and will commit them with its cursor
            return True
        owned = False
        try:
            if isinstance(
                result, (types.PaymentsPaymentResult, types.MessagesInvitedUsers, types.MessagesChatInviteJoinResultOk)
            ):
                # Embedded Updates are subject to the same SEQ and login checks as a top-level result
                owned = True
                result = result.updates
            if isinstance(
                result,
                (
                    types.UpdateShortSentMessage,
                    types.MessagesAffectedMessages,
                    types.MessagesAffectedHistory,
                    types.MessagesAffectedFoundMessages,
                ),
            ):
                short_sent = None
                if plain_request and isinstance(result, types.UpdateShortSentMessage) and result.media is not None:
                    short_sent = (request, result)
                result = _RpcResultPts(
                    result.pts, result.pts_count, _rpc_channel_id(request), getattr(result, "date", None), short_sent
                )
            elif isinstance(
                result,
                (
                    types.MessagesDialogs,
                    types.MessagesDialogsSlice,
                    types.MessagesPeerDialogs,
                    types.MessagesChatFull,
                    types.MessagesChannelMessages,
                    types.MessagesForumTopics,
                ),
            ):
                states = _channel_snapshots(request, result)
                if not states and isinstance(result, (types.MessagesChannelMessages, types.MessagesForumTopics)):
                    return False
                result = _ChannelSnapshots(result, states)
            elif not isinstance(
                result,
                (
                    types.Updates,
                    types.UpdatesCombined,
                    types.UpdatesTooLong,
                    types.UpdateShort,
                    types.UpdateShortMessage,
                    types.UpdateShortChatMessage,
                ),
            ):
                return False
            generation = self._login_generation
            try:
                events = await self._commit_updates((result,))
            except _InterruptedRecovery as interrupted:
                events = interrupted.events
                if not self._retry_difference_later(result, interrupted.error):
                    self._request_difference()
            else:
                if isinstance(result, _ChannelSnapshots):
                    return generation != self._login_generation or result.peers_observed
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
            if not self._retry_difference_later(result, exc):
                self._request_difference()
        return owned

    async def _seed_channels(self, snapshots: _ChannelSnapshots) -> bool:
        """Seed missing channel cursors without jumping over any pending updates for known channels.

        Args:
            snapshots: RPC result and the channel IDs and PTS values it represents.
        """
        missing = {
            channel_id: pts for channel_id, pts in snapshots.states if pts > 0 and not self._channel_pts(channel_id)
        }
        for channel_id, pts in missing.items():
            self._set_channel_pts(channel_id, pts)
        if not missing and not isinstance(
            snapshots.result,
            types.MessagesChatFull | types.MessagesPeerDialogs | types.MessagesDialogs | types.MessagesDialogsSlice,
        ):
            return False
        entities = _entries_from_raw(snapshots.result)
        await self._remember_entities(entities)
        snapshots.peers_observed = True
        return bool(missing or entities)

    async def _fetch_peer_info(self, request: object) -> object:
        """Fetch peer metadata during recovery without recursively committing the same RPC result.

        Args:
            request: Full chat or channel query.
        """
        self._peer_probe = request
        try:
            full = await self._invoke_recovery(request)
        finally:
            self._peer_probe = None
        await self._remember_entities(_entries_from_raw(full))
        return full

    async def handle_raw_update(self, raw_update: object) -> None:
        """Process one raw update inline, persist its state, then emit its public events.

        Gap recovery and cursor mutation use the manager's state lock. Recovered events are date-ordered within a difference response. Independent input calls have no global delivery-order guarantee.

        Args:
            raw_update: Decoded Telegram update or update-container object to process.

        Raises:
            Exception: Propagates storage, RPC, gap-recovery, queue and handler failures.
        """
        started = time.perf_counter()
        generation = self._login_generation
        failure = None
        try:
            events = await self._commit_updates((raw_update,))
        except _InterruptedRecovery as interrupted:
            events = interrupted.events
            failure = interrupted.error
        for event in events:
            if generation != self._login_generation:
                break
            await self.emit_update(event)
        if failure is not None:
            raise failure
        _emit_update_event(
            "updates.handle_raw", started, outcome="success", raw_type=type(raw_update).__name__, emitted=len(events)
        )

    async def _commit_updates(self, raw_updates: tuple[object, ...] | list[object]) -> list[Update]:
        """Commit queued updates together and return their public events in input order.

        Args:
            raw_updates: Raw updates, differences, or RPC counters ready for processing.
        """
        generation = self._login_generation
        async with self._state_lock:
            if generation != self._login_generation:
                return []
            progress = None
            try:
                await self._ensure_loaded()
                events: list[Update] = []
                progress = _CommitProgress(generation, self._current_cursor(), events)
                changed = False
                for progress.item, raw_update in enumerate(raw_updates):
                    if isinstance(raw_update, _CommittedEvents):
                        events.extend(raw_update.events)
                    elif isinstance(raw_update, _LoggedOutUpdates):
                        for unit in raw_update.units:
                            events.extend(self._apply_update_unit(unit))
                    elif isinstance(raw_update, _ChannelSnapshots):
                        changed |= await self._seed_channels(raw_update)
                    else:
                        await self._process_raw_update(raw_update, progress=progress)
                        changed = True
                if changed:
                    await self._persist_cursor(generation)
                self._publish_notifications()
            except asyncio.CancelledError:
                # A backend may have completed its write before delivering cancellation
                self._cursor = None
                raise
            except _StoredLoginChanged:
                if generation == self._login_generation:
                    self._invalidate_login()
                return []
            except Exception as exc:
                if generation != self._login_generation:
                    return []
                if progress is not None:
                    self._restore_cursor(progress.baseline)
                    if progress.saved_item is not None:
                        raise _InterruptedRecovery(exc, progress) from exc
                raise
            finally:
                self._pending_entities.clear()
                self._pending_notifications.clear()
                self._delivery_reports.clear()
                self._batch_peers = None
        return events if generation == self._login_generation else []

    def _publish_notifications(self) -> None:
        """Publish configuration, business connection and Gateway notifications after a successful commit"""
        for notification in self._pending_notifications:
            if isinstance(notification, _RpcResultPts):
                if self._observe_short_sent is not None and notification.short_sent is not None:
                    try:
                        self._observe_short_sent(*notification.short_sent, self._account.id if self._account else None)
                    except Exception as exc:
                        _LOGGER.error("Sent media notification failed: %s", type(exc).__name__)
                continue
            if isinstance(notification, tuple):
                if self._observe_chats is not None:
                    self._observe_chats(notification)
                continue
            callback = (
                self.on_business_connection
                if isinstance(notification, types.BotBusinessConnection)
                else self.on_config_change
            )
            if callback is not None:
                try:
                    callback(notification)
                except Exception as exc:
                    _LOGGER.error("Update notification failed: %s", type(exc).__name__)
        self._pending_notifications.clear()
        if self.on_delivery_report is not None:
            while self._delivery_reports:
                _, (peer, ids) = self._delivery_reports.popitem()
                try:
                    self.on_delivery_report(peer, tuple(ids))
                except Exception as exc:
                    _LOGGER.error("Message delivery notification failed: %s", type(exc).__name__)

    async def _checkpoint(self, progress: _CommitProgress) -> None:
        """Save the intermediate state before asking for the next page, which acknowledges QTS.

        Args:
            progress: Active transaction and events committed up to this point.
        """
        await self._persist_cursor(progress.generation)
        progress.baseline = self._current_cursor()
        progress.saved_item = progress.item
        progress.saved_events = len(progress.events)
        self._pending_entities.clear()
        self._batch_peers = None
        self._publish_notifications()

    async def emit_update(self, update: Update) -> None:
        """Offer a normalized update to consumers, then invoke matching handlers sequentially.

        Registered handlers without an active iterator receive updates without retaining iterator copies. Otherwise public-queue admission precedes handlers, and a rejected item is not passed to handlers. Matching registered types are visited in registration-mapping order and each handler is awaited before the next one when it returns an awaitable.

        Args:
            update: Normalized public update to queue and dispatch.

        Raises:
            asyncio.QueueFull: If the public queue is full and policy is ``"raise"``.
            Exception: Propagates a matching handler failure.
        """
        if self.on_raw_update is not None and isinstance(update.raw, TLObject):
            try:
                self.on_raw_update(update.raw)
            except Exception as exc:
                _LOGGER.error("Raw update notification failed: %s", type(exc).__name__)
        if (
            self._prepare_message is not None
            and isinstance(update, NewMessage)
            and update.message is not None
            and update.message.media is not None
        ):
            message = self._prepare_message(update.message)
            if message is not update.message:
                update = replace(update, message=message)
        queue_update = self._iterator_count > 0 or not self._handlers or not any(self._handlers.values())
        if queue_update and not await self._offer_queue(self._updates, update):
            record_metric(
                "updates.queue_dropped", 1, attributes={"queue": "public", "policy": self._config.update_queue_overflow}
            )
            return
        if not self._handlers:
            return
        generation = self._login_generation
        for update_type, handlers in self._handlers.items():
            if isinstance(update, update_type):
                for handler in handlers:
                    if generation != self._login_generation:
                        return
                    try:
                        result = handler(update)
                        if result is not None:
                            await result
                    except Exception as exc:
                        if asyncio.current_task() is not self._task or self._config.update_queue_overflow == "raise":
                            raise
                        _LOGGER.error("Update handler failed: %s", type(exc).__name__)
                        record_metric("updates.handler_errors", 1, attributes={"error_type": type(exc).__name__})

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

    async def sync_state(self, *, include_entities: bool = True) -> UpdateCursor:
        """Fetch Telegram's current global update state and persist it atomically.

        Args:
            include_entities: Include a detached snapshot of all persisted peers in the returned cursor. Disable when only the counters are needed.

        Returns:
            The loaded cursor after replacing its global PTS, QTS, sequence and date fields.

        Raises:
            TypeError: If ``updates.getState`` does not return ``updates.State``.
            Exception: Propagates RPC and session-storage failures.
        """
        generation = self._login_generation
        async with self._state_lock:
            self._check_login(generation)
            await self._ensure_loaded()
            baseline = self._current_cursor()
            try:
                await self._fetch_state()
                peers = await self._persist_cursor(generation, include_entities=include_entities)
            except asyncio.CancelledError:
                self._cursor = None
                raise
            except _StoredLoginChanged:
                if generation == self._login_generation:
                    self._invalidate_login()
                raise
            except Exception:
                if generation == self._login_generation:
                    self._restore_cursor(baseline)
                raise
            entities = tuple(entity_reference_from_peer(peer) for peer in peers) if include_entities else ()
            return replace(self._current_cursor(), entities=entities)

    async def _fetch_state(self) -> None:
        """Fetch the current common, secret and sequence cursors while holding the state lock"""
        result = await self._invoke_recovery(functions.UpdatesGetState())
        if not isinstance(result, types.UpdatesState):
            raise TypeError("updates.getState returned a non-updates.State result")
        # A successful state query also validates an imported authorization without a cached identity
        self._unbound_key = False
        self._set_cursor(
            self._global_cursor().with_state(pts=result.pts, qts=result.qts, seq=result.seq, date=result.date)
        )

    async def _drain_raw_updates(self) -> None:
        """Continuously process raw queue entries until the task is cancelled or fails."""
        drainer = asyncio.current_task()
        while self._task is drainer:
            raw_update = await self._raw_updates.get()
            generation = self._login_generation
            batch: list[object] = []
            if self._difference_timer is None:
                self._difference_needed |= self._deferred_difference
                self._deferred_difference = False
                if self._deferred:
                    batch.extend(self._deferred)
                    self._deferred.clear()
            if raw_update is not _RETRY_READY:
                batch.append(raw_update)
            if self._config.update_queue_overflow != "raise":
                for _ in range(min(self._raw_updates.qsize(), 31)):
                    batch.append(self._raw_updates.get_nowait())
            if self._difference_needed:
                self._difference_needed = False
                if not batch or not isinstance(batch[0], types.UpdatesTooLong):
                    batch.insert(0, types.UpdatesTooLong())
            try:
                events = await self._commit_updates(batch)
            except Exception as exc:
                events = await self._retry_batch(batch, exc, generation)
            else:
                if self._difference_timer is None:
                    self._difference_retry_delay = _INITIAL_RECOVERY_RETRY_DELAY
            if events and generation == self._login_generation:
                pending = deque(events)
                self._dispatching_events = pending
                token = _DISPATCHING_EVENTS.set(pending)
                try:
                    while pending and self._task is drainer:
                        await self.emit_update(pending.popleft())
                finally:
                    _DISPATCHING_EVENTS.reset(token)
                    self._dispatching_events = None

    async def _retry_batch(self, batch: list[object], failure: Exception, generation: int) -> list[Update]:
        """Retain completed pages and retry only uncommitted input after a failed batch.

        Args:
            batch: Updates from the failed transaction.
            failure: Original error, possibly carrying a committed prefix.
            generation: Login owning the failed input.
        """
        events: list[Update] = []
        if isinstance(failure, _InterruptedRecovery):
            events = failure.events
            batch = batch[failure.item :]
            failure = failure.error
        _LOGGER.error("Update processing failed: %s", type(failure).__name__)
        record_metric("updates.processing_errors", 1, attributes={"error_type": type(failure).__name__})
        if len(batch) == 1 and self._retry_difference_later(batch[0], failure):
            return events
        if self._config.update_queue_overflow == "raise" and not isinstance(failure, FloodWait):
            raise failure
        for item in batch:
            if generation != self._login_generation:
                break
            if isinstance(failure, FloodWait) and not isinstance(item, _CommittedEvents):
                self._retry_difference_later(item, failure)
                continue
            try:
                events.extend(await self._commit_updates((item,)))
            except Exception as retry_error:
                if isinstance(retry_error, _InterruptedRecovery):
                    events.extend(retry_error.events)
                    retry_error = retry_error.error
                _LOGGER.error("Could not commit update after retry: %s", type(retry_error).__name__)
                record_metric("updates.processing_errors", 1, attributes={"error_type": type(retry_error).__name__})
                self._retry_difference_later(item, retry_error)
        return events

    async def _ensure_loaded(self) -> None:
        """Restore counters and duplicate keys, loading client-cached peers only as needed"""
        if self._cursor is not None:
            return
        generation = self._login_generation
        revision = self._storage.domain_revisions().get("peers")
        payload = await _load_without_peers(self._storage)
        self._check_login(generation)
        record = load_session_record(payload, self._config.dc_id)
        self._account = record.user
        self._auth_key = record.auth_key
        imported = record.metadata.get("session_import_format") == "telethon-v1" and not record.metadata.get(
            "update_state_bootstrap_required"
        )
        self._unbound_key = record.auth_key is not None and record.user is None and not imported
        self._known_peers = None
        if record.peers and revision is not None and revision == self._storage.domain_revisions().get("peers"):
            self._known_peers = (revision, {(peer.kind, peer.id) for peer in record.peers})
        self._restore_cursor(UpdateCursor.from_record(record, duplicate_window=self._config.update_duplicate_window))

    def _restore_cursor(self, cursor: UpdateCursor) -> None:
        """Restore the cursor and its duplicate window together.

        Args:
            cursor: Last committed update state.
        """
        self._cursor = cursor
        self._channels = {state.channel_id: state for state in cursor.channel_cursors}
        self._changed_channels.clear()
        self._duplicates = DuplicateTracker(cursor.duplicate_keys, max_size=self._config.update_duplicate_window)

    def _channel_pts(self, channel_id: int) -> int:
        """Return the working counter for a channel, including uncommitted changes.

        Args:
            channel_id: Channel whose mailbox is being compared.
        """
        state = self._channels.get(channel_id)
        return state.pts if state is not None else 0

    def _set_channel_pts(self, channel_id: int, pts: int, date: datetime | None = None) -> None:
        """Stage a channel counter without rebuilding the immutable cursor for every message.

        Args:
            channel_id: Channel owning the updated counter.
            pts: Latest applied channel counter.
            date: Channel observation time, defaulting to the current global cursor date.
        """
        self._channels[channel_id] = ChannelUpdateCursor(
            channel_id, pts, self._global_cursor().date if date is None else date
        )
        self._changed_channels.add(channel_id)

    async def _persist_cursor(self, generation: int, *, include_entities: bool = False) -> tuple[PeerCacheEntry, ...]:
        """Persist updates only if the login still matches when storage actually runs the mutation.

        Args:
            generation: Login active before the first update or recovery RPC in this transaction.
            include_entities: Request every peer for a public cursor snapshot, otherwise only affected peers are needed.

        Returns:
            Reconciled peers visible to the mutation, possibly restricted to the requested identities.
        """
        self._check_login(generation)
        cursor = self._current_cursor().with_duplicate_keys(self._duplicates.keys())
        channels = tuple(self._channels[channel_id] for channel_id in self._changed_channels)
        observations = tuple(self._pending_entities)
        account = self._account
        auth_key = self._auth_key
        committed_peers: tuple[PeerCacheEntry, ...] = ()

        def persist(payload):
            """Rebuild the session record with the manager's current persisted update state.

            Args:
                payload: Latest stored session mapping supplied by ``storage.mutate``.
            """
            nonlocal account, auth_key, committed_peers
            self._check_login(generation)
            record = load_session_record(payload, self._config.dc_id)
            self._check_stored_login(record)
            auth_key = record.auth_key
            peers = _merge_observed_peers(record.peers, observations) if observations else record.peers
            committed_peers = peers
            account = _updated_account(record.user, peers, observations) if observations else record.user
            return SessionRecord(
                dc_id=record.dc_id,
                auth_key=record.auth_key,
                dc_options=record.dc_options,
                user=account,
                update_state=cursor.to_update_state(),
                peers=peers,
                metadata=metadata_with_duplicate_keys(
                    record.metadata, cursor.duplicate_keys, channels, merge_channels=True
                ),
            )

        if isinstance(self._storage, _CachedSessionStorage):
            keys = _entity_keys(entity for entity, _ in observations) if observations and not include_entities else None
            await self._storage._commit_update(
                persist, preserve_peers=not observations and not include_entities, peer_keys=keys
            )
        elif (
            not observations
            and not include_entities
            and (type(self._storage) is InMemorySessionStorage or type(self._storage) is EncryptedSQLiteSessionStorage)
        ):
            # Standalone update managers can preserve the peer domain without adding a client cache
            await self._storage._mutate(persist, preserve_peers=True)
        else:
            await self._storage.mutate(persist)
        self._check_login(generation)
        self._account = account
        self._auth_key = auth_key
        self._changed_channels.clear()
        if observations and not isinstance(self._storage, _CachedSessionStorage):
            # Direct backends supply a complete snapshot, client caches serve peers by identity instead
            cursor = replace(cursor, entities=tuple(entity_reference_from_peer(peer) for peer in committed_peers))
        self._cursor = cursor
        return committed_peers

    def _apply_single_message(self, envelope: types.Updates, events: list[Update]) -> bool:
        """Apply one ordinary in-order message, deferring all gaps and peer observations to the general path.

        Args:
            envelope: Live non-combined updates container.
            events: Accepted public events in this transaction.
        """
        if (
            envelope.users
            or envelope.chats
            or not isinstance(envelope.updates, (tuple, list))
            or len(envelope.updates) != 1
        ):
            return False
        update = envelope.updates[0]
        if type(update) is not types.UpdateNewMessage and type(update) is not types.UpdateNewChannelMessage:
            return False
        message = update.message
        if type(message) is not types.Message:
            return False
        cursor = self._global_cursor()
        if envelope.seq and envelope.seq != cursor.seq + 1:
            return False
        peer = message.peer_id
        if isinstance(peer, types.PeerChannel):
            if type(peer.channel_id) is not int:
                return False
            channel_id = peer.channel_id
            pts = self._channel_pts(channel_id)
        elif type(update) is types.UpdateNewMessage:
            channel_id = None
            pts = cursor.pts
        else:
            return False
        if (
            type(update.pts_count) is not int
            or update.pts_count <= 0
            or type(update.pts) is not int
            or update.pts != pts + update.pts_count
        ):
            return False
        self._append_message(message, update, events)
        next_cursor = cursor.with_state(
            pts=update.pts if channel_id is None else None, seq=envelope.seq or None, date=envelope.date
        )
        if channel_id is not None:
            self._set_channel_pts(channel_id, update.pts, next_cursor.date)
        self._set_cursor(next_cursor)
        return True

    async def _process_raw_update(self, raw_update: object, *, progress: _CommitProgress | None = None) -> list[Update]:
        """Detect gaps, recover when needed, apply units and return normalized events.

        Args:
            raw_update: Decoded Telegram update or container to inspect and apply.
            progress: Active batch for durable recovery checkpoints, omitted for standalone conversions.
        """
        events = progress.events if progress is not None else []
        if type(raw_update) is types.Updates and self._apply_single_message(raw_update, events):
            return events
        if isinstance(raw_update, types.UpdatesDifferenceTooLong):
            await self._fetch_state()
            return await self._recover_gap(progress=progress)
        if isinstance(raw_update, types.UpdatesDifferenceSlice):
            events.extend(await self._apply_difference(raw_update))
            if progress is not None:
                await self._checkpoint(progress)
            if progress is None:
                events.extend(await self._recover_gap())
                return _ordered_events(events)
            return await self._recover_gap(progress=progress)
        if isinstance(raw_update, (types.UpdatesDifferenceEmpty, types.UpdatesDifference)):
            events.extend(await self._apply_difference(raw_update))
            return events
        if isinstance(raw_update, types.UpdatesTooLong):
            return await self._recover_gap(progress=progress)
        units = _iter_update_units(raw_update)
        seq_start = getattr(raw_update, "seq_start", getattr(raw_update, "seq", 0))
        stale = seq_start and seq_start <= self._global_cursor().seq
        if not stale:
            if self._observe_chats is not None and (chats := getattr(raw_update, "chats", ())):
                self._pending_notifications.append(tuple(chats))
            if entities := _entries_from_raw(raw_update):
                await self._remember_entities(entities)

        # Message box counters are independent of SEQ, including in an already seen envelope
        remaining: list[RawUpdateUnit] = []
        for unit in _ordered_units(units):
            raw = unit.raw
            if isinstance(raw, types.UpdateChannelTooLong):
                recovered = await self._recover_channel_gap(raw.channel_id, initial_pts=raw.pts, progress=progress)
                if progress is None and recovered is not None:
                    events.extend(recovered)
                continue
            pts = getattr(raw, "pts", None)
            qts = getattr(raw, "qts", None)
            if pts is None and qts is None:
                remaining.append(unit)
                continue
            channel_id = _channel_id_from_update(raw) if pts is not None else None
            if channel_id is None and isinstance(raw, (types.UpdateNewChannelMessage, types.UpdateEditChannelMessage)):
                # A peerless messageEmpty cannot identify which channel's PTS should advance
                if self._account is not None:
                    recovered = await self._recover_gap(progress=progress)
                    if progress is None:
                        events.extend(recovered)
                continue
            if channel_id is not None and pts is not None:
                current_pts = self._channel_pts(channel_id)
                if current_pts and pts > current_pts + (getattr(raw, "pts_count", None) or 0):
                    recovered = await self._recover_channel_gap(channel_id, progress=progress)
                    if recovered is None:
                        continue
                    if progress is None:
                        events.extend(recovered)
            elif (
                self._pts_gap(raw)
                or self._qts_gap(raw)
                or (
                    isinstance(raw, (types.UpdateShortMessage, types.UpdateShortChatMessage))
                    and await self._incomplete_short_message(raw)
                )
            ):
                recovered = await self._recover_gap(progress=progress)
                if progress is None:
                    events.extend(recovered)
            events.extend(self._apply_update_unit(unit, check_gap=True))

        if self._sequence_gap(raw_update):
            recovered = await self._recover_gap(progress=progress)
            if progress is None:
                events.extend(recovered)
        if not seq_start or seq_start == self._global_cursor().seq + 1:
            for unit in remaining:
                events.extend(await self._apply_other_update(unit))
            self._apply_sequence(raw_update)
        elif self._sequence_gap(raw_update) and isinstance(raw_update, (types.Updates, types.UpdatesCombined)):
            self._retry_difference_later(
                types.UpdatesCombined(
                    updates=tuple(unit.raw for unit in remaining),
                    users=(),
                    chats=(),
                    seq_start=seq_start,
                    seq=raw_update.seq,
                    date=raw_update.date,
                )
            )
        return events

    async def _incomplete_short_message(self, raw: types.UpdateShortMessage | types.UpdateShortChatMessage) -> bool:
        """Check referenced peers before accepting an abbreviated message from a signed-in account.

        Args:
            raw: Decoded individual update.
        """
        if self._account is None and (self._auth_key is None or self._unbound_key):
            return False
        if raw.pts < self._global_cursor().pts + raw.pts_count:
            return False
        # Abbreviated messages carry no peer vector, so avoid materializing the full durable cache on each one
        revision = self._storage.domain_revisions().get("peers")
        known = self._known_peers[1] if self._known_peers is not None and revision == self._known_peers[0] else None
        required = {
            key
            for key in _short_message_peers(raw)
            if (known is None or key not in known) and (self._account is None or key != ("user", self._account.id))
        }
        if not required:
            return False
        peers = await self._peer_baseline(required)
        if revision is not None and revision == self._storage.domain_revisions().get("peers"):
            if known is None:
                known = set()
                self._known_peers = (revision, known)
            known.update(key for key in required if key in peers)
        for key in required:
            if key not in peers and not any((entry.kind, entry.id) == key for entry, _ in self._pending_entities):
                return True
        return False

    async def _apply_other_update(self, unit: RawUpdateUnit) -> list[Update]:
        """Apply peer changes only after accepting the containing sequence.

        Args:
            unit: An update accepted by SEQ or an authoritative difference response.
        """
        raw = unit.raw
        if isinstance(raw, (types.UpdateUserName, types.UpdateUserPhone)):
            await self._remember_entities((_user_delta(raw),))
        else:
            version = _chat_version(raw)
            if version is not None and not await self._apply_chat_version(raw, *version):
                return []
        return self._apply_update_unit(unit)

    async def _apply_chat_version(self, raw: object, chat_id: int, version: int) -> bool:
        """Require a contiguous basic group version or fetch a fresh chat instead.

        Args:
            raw: Basic group membership, permissions or participant revision.
            chat_id: Basic group identifier.
            version: Group revision of this update.
        """
        info = {}
        for entity, _ in reversed(self._pending_entities):
            if entity.kind == "chat" and entity.id == chat_id:
                info = entity.raw or {}
                break
        else:
            cached = (await self._peer_baseline({("chat", chat_id)})).get(("chat", chat_id))
            if cached is not None:
                info = cached.raw or {}
        current = info.get("version")
        if type(current) is not int or version > current + 1:
            try:
                await self._fetch_peer_info(functions.MessagesGetFullChat(chat_id=chat_id))
            except RpcError as exc:
                if exc.rpc_error_name not in {"CHAT_ID_INVALID", "PEER_ID_INVALID"}:
                    raise
            return False
        if version <= current:
            return False
        delta = {"version": version, "_miniproto_complete": False}
        count = info.get("participants_count")
        if isinstance(raw, types.UpdateChatParticipants):
            delta["participants_count"] = len(raw.participants.participants)
        elif type(count) is int:
            delta["participants_count"] = max(
                0,
                count
                + int(isinstance(raw, types.UpdateChatParticipantAdd))
                - int(isinstance(raw, types.UpdateChatParticipantDelete)),
            )
        await self._remember_entities((PeerCacheEntry(kind="chat", id=chat_id, raw=delta),))
        return True

    async def _recover_gap(self, *, progress: _CommitProgress | None = None) -> list[Update]:
        """Recover a global PTS/sequence gap while Telegram returns advancing slices.

        Args:
            progress: Active batch for durable recovery checkpoints.

        Returns:
            Events in server page order, sorted by timestamp within each page with ties preserved.

        Raises:
            TypeError: If Telegram returns an unexpected difference type.
            RuntimeError: If an intermediate response fails to advance the update state.
        """
        started = time.perf_counter()
        record_metric("updates.gaps", 1)
        recovered = progress.events if progress is not None else []
        start = len(recovered)
        if self._global_cursor().pts == 0:
            await self._fetch_state()
        if progress is not None and self._global_cursor().qts > progress.baseline.qts:
            await self._checkpoint(progress)
        reset = False
        rounds = 0
        while True:
            rounds += 1
            cursor = self._global_cursor()
            try:
                # pts_total_limit can intentionally discard older events, bound individual pages instead
                difference = await self._invoke_recovery(
                    functions.UpdatesGetDifference(
                        pts=cursor.pts,
                        date=int(cursor.date.timestamp()),
                        qts=cursor.qts,
                        pts_limit=1000,
                        qts_limit=1000,
                    )
                )
            except RpcError as exc:
                if reset or (exc.rpc_error_name not in _INVALID_CURSOR_ERRORS and exc.rpc_error_name != "DATE_EMPTY"):
                    raise
                await self._fetch_state()
                reset = True
                continue
            if not isinstance(
                difference,
                types.UpdatesDifferenceEmpty
                | types.UpdatesDifference
                | types.UpdatesDifferenceSlice
                | types.UpdatesDifferenceTooLong,
            ):
                raise TypeError("updates.getDifference returned a non-updates.Difference result")
            if isinstance(difference, types.UpdatesDifferenceTooLong):
                if reset:
                    raise RuntimeError("updates.getDifference repeatedly rejected a fresh state")
                reset = True
            recovered.extend(await self._apply_difference(difference))
            if not isinstance(difference, (types.UpdatesDifferenceSlice, types.UpdatesDifferenceTooLong)):
                _emit_update_event(
                    "updates.recover_gap", started, outcome="success", rounds=rounds, emitted=len(recovered) - start
                )
                return recovered
            current = self._global_cursor()
            if isinstance(difference, types.UpdatesDifferenceSlice) and (
                current.pts < cursor.pts or current.qts < cursor.qts or current.seq < cursor.seq
            ):
                raise RuntimeError("updates.getDifference returned a regressing intermediate state")
            if (
                current.pts <= cursor.pts
                and current.qts <= cursor.qts
                and current.seq <= cursor.seq
                and current.date <= cursor.date
            ):
                raise RuntimeError("updates.getDifference made no progress")
            if progress is not None:
                await self._checkpoint(progress)

    async def _recover_channel_gap(
        self, channel_id: int, *, initial_pts: int | None = None, progress: _CommitProgress | None = None
    ) -> list[Update] | None:
        """Recover one channel PTS gap when a cached access hash permits the RPC.

        Recovery uses the durable channel hash or one learned from the current envelope. Non-final responses must advance the channel cursor.

        Args:
            channel_id: Telegram channel identifier whose PTS gap is recovered.
            progress: Active batch for durable recovery checkpoints.
            initial_pts: Starting PTS from ``updateChannelTooLong`` when no channel cursor is stored.

        Raises:
            TypeError: If Telegram returns an unexpected channel-difference type.
            RuntimeError: If a non-final response fails to advance the channel cursor.
        """
        started = time.perf_counter()
        if initial_pts and self._channel_pts(channel_id) == 0:
            self._set_channel_pts(channel_id, initial_pts)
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
        record_metric("updates.channel_gaps", 1)
        recovered = progress.events if progress is not None else []
        start = len(recovered)
        rounds = 0
        reset = False
        while True:
            rounds += 1
            pts = self._channel_pts(channel_id)
            try:
                if pts == 0:
                    full = await self._fetch_peer_info(functions.ChannelsGetFullChannel(channel=input_channel))
                    channel = getattr(full, "full_chat", None)
                    initial_pts = _optional_int_attr(channel, "pts")
                    if not initial_pts or getattr(channel, "id", channel_id) != channel_id:
                        raise TypeError("channels.getFullChannel did not return the requested channel state")
                    self._set_channel_pts(channel_id, initial_pts)
                    pts = initial_pts
                    reset = True
                difference = await self._invoke_recovery(
                    functions.UpdatesGetChannelDifference(
                        channel=input_channel, filter=types.ChannelMessagesFilterEmpty(), pts=pts, limit=100
                    )
                )
            except RpcError as exc:
                if not reset and exc.rpc_error_name in _INVALID_CURSOR_ERRORS:
                    self._set_channel_pts(channel_id, 0)
                    reset = True
                    continue
                if exc.rpc_error_name not in _INACCESSIBLE_CHANNEL_ERRORS:
                    raise
                # A former membership must not prevent the account difference from advancing
                _emit_update_event(
                    "updates.recover_channel_gap",
                    started,
                    outcome="error",
                    error_type=exc.rpc_error_name,
                    channel_id=channel_id,
                )
                return recovered if len(recovered) > start else None
            if not isinstance(
                difference,
                types.UpdatesChannelDifferenceEmpty
                | types.UpdatesChannelDifference
                | types.UpdatesChannelDifferenceTooLong,
            ):
                raise TypeError("updates.getChannelDifference returned a non-channel difference result")
            recovered.extend(await self._apply_channel_difference(channel_id, difference))
            if getattr(difference, "final", True):
                _emit_update_event(
                    "updates.recover_channel_gap",
                    started,
                    outcome="success",
                    channel_id=channel_id,
                    rounds=rounds,
                    emitted=len(recovered) - start,
                )
                return recovered
            if self._channel_pts(channel_id) <= pts:
                raise RuntimeError("updates.getChannelDifference made no progress")
            if progress is not None:
                await self._checkpoint(progress)

    async def _apply_difference(self, difference: object) -> list[Update]:
        """Apply a global difference response and update cursor/entity state.

        Args:
            difference: Decoded result of ``updates.getDifference``.
        """
        if self._observe_chats is not None and (chats := getattr(difference, "chats", ())):
            self._pending_notifications.append(tuple(chats))
        await self._remember_entities(_entries_from_raw(difference))
        if isinstance(difference, types.UpdatesDifferenceEmpty):
            self._set_cursor(self._global_cursor().with_state(seq=difference.seq, date=difference.date))
            return []
        if isinstance(difference, types.UpdatesDifferenceTooLong):
            await self._fetch_state()
            return []
        if isinstance(difference, (types.UpdatesDifference, types.UpdatesDifferenceSlice)):
            events = self._difference_messages(difference.new_messages)
            for message in difference.new_encrypted_messages:
                events.extend(self._apply_update_unit(RawUpdateUnit(raw=message)))
            for unit in _ordered_units(tuple(RawUpdateUnit(raw=update) for update in difference.other_updates)):
                update = unit.raw
                if isinstance(update, types.UpdateChannelTooLong):
                    recovered = await self._recover_channel_gap(update.channel_id, initial_pts=update.pts)
                    if recovered is not None:
                        events.extend(recovered)
                elif getattr(update, "pts", None) is not None and _channel_id_from_update(update) is not None:
                    # The common difference owns no channel PTS, so validate those separately
                    events.extend(await self._process_raw_update(update))
                else:
                    events.extend(await self._apply_other_update(unit))
            state = (
                difference.intermediate_state
                if isinstance(difference, types.UpdatesDifferenceSlice)
                else difference.state
            )
            if not isinstance(state, types.UpdatesState):
                raise TypeError("updates.getDifference returned an invalid state")
            self._set_cursor(
                self._global_cursor().with_state(pts=state.pts, qts=state.qts, seq=state.seq, date=state.date)
            )
            return _ordered_events(events)
        return []

    async def _apply_channel_difference(self, channel_id: int, difference: object) -> list[Update]:
        """Apply one channel difference response and update that channel's cursor.

        Args:
            channel_id: Channel whose cursor is updated.
            difference: Decoded result of ``updates.getChannelDifference``.
        """
        if self._observe_chats is not None and (chats := getattr(difference, "chats", ())):
            self._pending_notifications.append(tuple(chats))
        await self._remember_entities(_entries_from_raw(difference))
        if isinstance(difference, types.UpdatesChannelDifferenceEmpty):
            self._set_channel_pts(channel_id, difference.pts)
            return []
        if isinstance(difference, types.UpdatesChannelDifference):
            events = self._difference_messages(difference.new_messages)
            for unit in _ordered_units(tuple(RawUpdateUnit(raw=update) for update in difference.other_updates)):
                if getattr(unit.raw, "qts", None) is not None or (
                    getattr(unit.raw, "pts", None) is not None and _channel_id_from_update(unit.raw) != channel_id
                ):
                    # The enclosing channel snapshot cannot bridge gaps in another message box
                    events.extend(self._apply_update_unit(unit, check_gap=True))
                else:
                    events.extend(await self._apply_other_update(unit))
            self._set_channel_pts(channel_id, difference.pts)
            return _ordered_events(events)
        if isinstance(difference, types.UpdatesChannelDifferenceTooLong):
            peer = getattr(difference.dialog, "peer", None)
            if peer is not None and (not isinstance(peer, types.PeerChannel) or peer.channel_id != channel_id):
                raise TypeError("updates.channelDifferenceTooLong dialog belongs to another peer")
            events = self._difference_messages(difference.messages)
            dialog_pts = _optional_int_attr(difference.dialog, "pts")
            if not dialog_pts:
                raise TypeError("updates.channelDifferenceTooLong dialog has no PTS")
            self._set_channel_pts(channel_id, dialog_pts)
            return _ordered_events(events)
        return []

    def _difference_messages(self, messages: Iterable[object]) -> list[Update]:
        """Normalize a page of messages whose counters belong to the enclosing difference.

        Args:
            messages: Raw messages from a common or channel recovery response.
        """
        events: list[Update] = []
        for message in messages:
            if type(message) is not types.Message:
                events.extend(self._apply_update_unit(RawUpdateUnit(raw=message)))
                continue
            self._append_message(message, message, events)
        return events

    def _append_message(self, message: types.Message, raw: object, events: list[Update]) -> None:
        """Append a new message once after its enclosing counters have been accepted.

        Args:
            message: Concrete Telegram message from a live envelope or difference.
            raw: Payload to retain on the public event.
            events: Accumulated events awaiting the enclosing commit.
        """
        key = _message_key(message)
        if key not in self._duplicates:
            events.append(self._new_message(message, raw))
            self._duplicates.add(key)

    def _new_message(self, raw_message: types.Message, raw_update: object) -> NewMessage:
        """Normalize one accepted message and stage any required delivery receipt.

        Args:
            raw_message: Concrete Telegram message with its own date and peer.
            raw_update: Public raw payload, either a live wrapper or the recovered message itself.
        """
        if (
            self.on_delivery_report is not None
            and raw_message.report_delivery_until_date is not None
            and not raw_message.out
            and self._account is not None
            and not self._account.is_bot
            and int(time.time()) > raw_message.report_delivery_until_date
            and (peer := _raw_peer_key(raw_message.peer_id)) is not None
        ):
            # Telegram's message constructor specifies a strictly later Unix time for this report
            self._delivery_reports.setdefault(peer, (raw_message.peer_id, []))[1].append(raw_message.id)
        from miniproto.messages import message_from_raw

        message = message_from_raw(raw_message, fallback_peer=_peer_from_raw_peer(raw_message.peer_id))
        return NewMessage(
            date=message.date, raw=raw_update, message=message, metadata={"raw_type": type(raw_update).__name__}
        )

    def _public_updates_from_raw(self, raw: object, fallback_date: object | None) -> list[Update]:
        """Convert supported raw updates to normalized public updates, preserving raw payloads.

        Args:
            raw: Decoded Telegram update or message to convert.
            fallback_date: Enclosing timestamp used when the raw payload carries no date.
        """
        if isinstance(raw, (types.UpdateNewMessage, types.UpdateNewChannelMessage)):
            message = raw.message
            if isinstance(message, types.Message):
                return [self._new_message(message, raw)]
            if isinstance(message, types.MessageEmpty):
                return []
            if isinstance(message, types.MessageService):
                return [Update(date=_raw_date(message, None), raw=raw)]
            return [Update(date=_raw_date(raw, None), raw=raw)]
        if isinstance(raw, types.Message):
            return [self._new_message(raw, raw)]
        date = _raw_date(raw, fallback_date)
        if isinstance(raw, (types.UpdateShortMessage, types.UpdateShortChatMessage)):
            if isinstance(raw, types.UpdateShortMessage):
                peer = Peer(id=raw.user_id, kind="user")
                metadata = _metadata(raw)
            else:
                peer = Peer(id=raw.chat_id, kind="chat")
                metadata = _metadata(raw, from_id=raw.from_id)
            normalized = Message(
                id=raw.id, peer=peer, text=raw.message, date=date, entities=tuple(raw.entities or ()), raw=raw
            )
            return [NewMessage(date=date, raw=raw, message=normalized, metadata=metadata)]
        return [Update(date=date, raw=raw)]

    def _apply_update_unit(self, unit: RawUpdateUnit, *, check_gap: bool = False) -> list[Update]:
        """Drop duplicate/stale units or convert a new unit while advancing cursor state.

        Args:
            unit: Raw update paired with any enclosing-container timestamp.
            check_gap: Reject unresolved live-update gaps, difference contents rely on their enclosing returned state.
        """
        raw = unit.raw
        if isinstance(raw, (types.UpdateChannelTooLong, types.MessageEmpty)):
            return []
        key = _raw_update_key(raw)
        cursor = self._global_cursor()
        pts = _optional_int_attr(raw, "pts")
        pts_count = _optional_int_attr(raw, "pts_count") or 0
        qts = _optional_int_attr(raw, "qts")
        channel_id = _channel_id_from_update(raw)
        if channel_id is None and isinstance(raw, (types.UpdateNewChannelMessage, types.UpdateEditChannelMessage)):
            return []
        current_pts = self._channel_pts(channel_id) if channel_id is not None else cursor.pts
        comparison_pts = current_pts
        if channel_id is not None and comparison_pts == 0 and pts is not None:
            comparison_pts = pts - pts_count
        expected_pts = comparison_pts + pts_count
        if check_gap and ((pts is not None and pts > expected_pts) or (qts is not None and qts > cursor.qts + 1)):
            self._retry_difference_later(unit)
            return []
        if (pts is not None and pts < expected_pts) or (qts is not None and qts <= cursor.qts):
            if key is not None:
                self._duplicates.add(key)
            return []
        duplicate = key is not None and key in self._duplicates
        if (
            not duplicate
            and self.on_config_change is not None
            and isinstance(raw, (types.UpdateConfig, types.UpdateDcOptions))
        ):
            self._pending_notifications.append(raw)
        if (
            not duplicate
            and self.on_business_connection is not None
            and isinstance(raw, types.UpdateBotBusinessConnect)
            and isinstance(raw.connection, types.BotBusinessConnection)
        ):
            self._pending_notifications.append(raw.connection)
        if not duplicate and isinstance(raw, _RpcResultPts) and raw.short_sent is not None:
            self._pending_notifications.append(raw)
        events = [] if duplicate or isinstance(raw, _RpcResultPts) else self._public_updates_from_raw(raw, unit.date)
        if key is not None:
            self._duplicates.add(key)
        next_cursor = cursor
        if pts is not None and channel_id is not None and pts > current_pts:
            date = (
                _raw_date(raw, unit.date) if getattr(raw, "date", None) is not None or unit.date is not None else None
            )
            self._set_channel_pts(channel_id, pts, date)
        elif pts is not None and channel_id is None and pts > next_cursor.pts:
            next_cursor = next_cursor.with_state(pts=pts)
        if qts is not None and qts > next_cursor.qts:
            next_cursor = next_cursor.with_state(qts=qts)
        self._set_cursor(next_cursor)
        return events

    def _pts_gap(self, raw_update: object) -> bool:
        """Return whether an individual common-mailbox update skips past the local PTS.

        Args:
            raw_update: Individual update already identified as belonging to the common mailbox.
        """
        pts = getattr(raw_update, "pts", None)
        return pts is not None and pts > self._global_cursor().pts + (getattr(raw_update, "pts_count", None) or 0)

    def _qts_gap(self, raw_update: object) -> bool:
        """Return whether an individual bot or secret-chat update skips the next QTS.

        Args:
            raw_update: Individual secondary update.
        """
        qts = getattr(raw_update, "qts", None)
        return qts is not None and qts > self._global_cursor().qts + 1

    def _sequence_gap(self, raw_update: object) -> bool:
        """Return whether a container sequence starts after the current global sequence.

        Args:
            raw_update: Raw update container whose sequence fields are inspected.
        """
        seq = _optional_int_attr(raw_update, "seq")
        if seq is None:
            return False
        seq_start = getattr(raw_update, "seq_start", seq)
        cursor = self._global_cursor()
        return seq_start > cursor.seq + 1

    def _apply_sequence(self, raw_update: object) -> None:
        """Save the enclosing server date even for unordered containers with a zero SEQ.

        Args:
            raw_update: Accepted container supplying a sequence and date.
        """
        if isinstance(raw_update, (types.Updates, types.UpdatesCombined)):
            self._set_cursor(self._global_cursor().with_state(seq=raw_update.seq or None, date=raw_update.date))

    async def _peer_baseline(self, keys: set[PeerKey]) -> dict[PeerKey, PeerCacheEntry]:
        """Read each requested identity once per stable peer revision in this transaction.

        Args:
            keys: Exact peer identities required by this observation or recovery.
        """
        revision = self._storage.domain_revisions().get("peers")
        batch = self._batch_peers
        if (
            batch is not None
            and revision == batch.revision
            and (batch.missing is None or all(key in batch.entries or key in batch.missing for key in keys))
        ):
            return batch.entries
        generation = self._login_generation
        if isinstance(self._storage, _CachedSessionStorage):
            payload = await self._storage._load_with_peers(keys)
        else:
            payload = await self._storage.load()
        record = load_session_record(payload, self._config.dc_id)
        self._check_login(generation)
        self._check_stored_login(record)
        current_peers = {(peer.kind, peer.id): peer for peer in record.peers}
        if revision is not None and revision == self._storage.domain_revisions().get("peers"):
            if batch is not None and revision == batch.revision and batch.missing is not None:
                batch.entries.update(current_peers)
                batch.missing.update(keys.difference(current_peers))
                return batch.entries
            missing = keys.difference(current_peers) if isinstance(self._storage, _CachedSessionStorage) else None
            self._batch_peers = _PeerBaseline(revision, current_peers, missing)
        return current_peers

    async def _remember_entities(self, entities: Iterable[PeerCacheEntry]) -> None:
        """Retain raw observations and their durable baselines separately from the recovery cursor

        Args:
            entities: Normalized peers or field changes extracted from raw update data.
        """
        collected = tuple(entities)
        if not collected:
            return
        current_peers = await self._peer_baseline(_entity_keys(collected))
        for entity in collected:
            if entity.kind == "user" and self._account is not None and entity.id == self._account.id:
                entity = replace(entity, kind="self")
            baseline = current_peers.get((entity.kind, entity.id))
            if baseline is None and entity.kind in {"user", "self"}:
                baseline = current_peers.get(("self" if entity.kind == "user" else "user", entity.id))
            # Partial deltas and basic chats need the same completeness and alias markers as cursor exports
            raw = entity.raw or {}
            if (
                "_miniproto_complete" not in raw
                or (raw["_miniproto_complete"] and "usernames" not in raw)
                or raw.get("title") == ""
            ):
                fields = dict(raw)
                if fields.setdefault("_miniproto_complete", False):
                    fields.setdefault("usernames", [])
                if not fields.get("title"):
                    fields.pop("title", None)
                entity = replace(entity, raw=fields)
            self._pending_entities.append((entity, baseline))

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
            if get_metrics_sink() is not None:
                record_metric("updates.queue_depth", queue.qsize(), attributes={"max_size": queue.maxsize})
            return True
        except asyncio.QueueFull:
            policy = self._config.update_queue_overflow
            if policy == "wait":
                generation = self._login_generation
                put = asyncio.create_task(queue.put(item))
                self._blocked_puts.add(put)
                try:
                    await put
                except asyncio.CancelledError:
                    task = asyncio.current_task()
                    if generation == self._login_generation or (task is not None and task.cancelling()):
                        raise
                    return False
                finally:
                    self._blocked_puts.discard(put)
                return generation == self._login_generation
            if queue is self._raw_updates and policy in {"drop_newest", "drop_oldest"}:
                self._request_difference()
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

    def _current_cursor(self) -> UpdateCursor:
        """Snapshot the working counters, materializing changed channels once per commit"""
        cursor = self._global_cursor()
        if self._changed_channels:
            return replace(cursor, channel_cursors=tuple(self._channels.values()))
        return cursor

    def _global_cursor(self) -> UpdateCursor:
        """Read the global counters without materializing pending changes to channel state.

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

    async def _recovery_peers(self, keys: set[PeerKey]) -> dict[PeerKey, PeerCacheEntry]:
        """Reconcile only the peer identities a pending recovery request can reference.

        Args:
            keys: Destination channel and any containing message source.
        """
        peers = await self._peer_baseline(keys)
        if not self._pending_entities:
            return peers
        observations = tuple(pair for pair in self._pending_entities if (pair[0].kind, pair[0].id) in keys)
        if not observations:
            return peers
        merged = _merge_observed_peers(tuple(peers[key] for key in keys if key in peers), observations)
        return {(peer.kind, peer.id): peer for peer in merged}

    async def _input_channel_for_channel(self, channel_id: int) -> object | None:
        """Resolve the strongest available channel hash or message reference in this login.

        Args:
            channel_id: Telegram channel identifier to convert for recovery RPCs.
        """
        key: PeerKey = ("channel", channel_id)
        peers = await self._recovery_peers({key})
        channel = peers.get(key)
        if channel is not None and not channel.access_hash and (self._account is None or not self._account.is_bot):
            context = (channel.raw or {}).get("_miniproto_from_message")
            if isinstance(context, list | tuple) and len(context) == 3:
                kind, source_id, _ = context
                if kind in ("user", "channel") and type(source_id) is int:
                    keys: set[PeerKey] = {key, (kind, source_id)}
                    if kind == "user":
                        keys.add(("self", source_id))
                    peers = await self._recovery_peers(keys)
                    channel = peers.get(key)
        if channel is None:
            if self._account is None or not self._account.is_bot:
                return None
            channel = PeerCacheEntry(kind="channel", id=channel_id)
        peer = _peer_with_context(channel, peers, self._account)
        try:
            return input_channel_from_peer(peer)
        except NotFound:
            return None


def _entity_keys(entities: Iterable[PeerCacheEntry]) -> set[PeerKey]:
    """Include both names for the account so that promotion retains its durable peer data.

    Args:
        entities: Incoming raw observations to reconcile with storage.
    """
    keys: set[PeerKey] = set()
    for entity in entities:
        keys.add((entity.kind, entity.id))
        if entity.kind in ("user", "self"):
            keys.add(("self" if entity.kind == "user" else "user", entity.id))
    return keys


def _updated_account(
    account: UserIdentity | None,
    peers: tuple[PeerCacheEntry, ...],
    observations: tuple[tuple[PeerCacheEntry, PeerCacheEntry | None], ...],
) -> UserIdentity | None:
    """Project accepted self changes, including explicit clears, into the account identity.

    Args:
        account: Authenticated user before this transaction.
        peers: Reconciled peer records respecting concurrent corrections.
        observations: Incoming observations and their admission baselines.
    """
    if account is None:
        return None
    own = [entry for entry, _ in observations if entry.id == account.id and entry.kind in {"user", "self"}]
    if not own:
        return account
    for peer in peers:
        if peer.id == account.id and peer.kind in {"user", "self"}:
            raw = dict(peer.raw or {})
            for key in ("_miniproto_replace_names", "_miniproto_replace_phone"):
                if any((entry.raw or {}).get(key) for entry in own):
                    raw[key] = True
            return _identity_updated_from_entries(account, (replace(peer, raw=raw),))
    return account


def _merge_observed_peers(
    existing: tuple[PeerCacheEntry, ...], observations: tuple[tuple[PeerCacheEntry, PeerCacheEntry | None], ...]
) -> tuple[PeerCacheEntry, ...]:
    """Merge transaction observations in order against one durable snapshot

    Args:
        existing: Current durable peers at mutation entry.
        observations: Ordered raw entities paired with their admission-time peer baselines.
    """
    snapshot = {(peer.kind, peer.id): peer for peer in existing}
    merged = dict(snapshot)
    for incoming, baseline in observations:
        if incoming.kind == "user" and ("self", incoming.id) in merged:
            incoming = replace(incoming, kind="self")
        key = (incoming.kind, incoming.id)
        promoted = ("user", incoming.id) if incoming.kind == "self" else None
        current = snapshot.get(key) or (snapshot.get(promoted) if promoted is not None else None)
        changed = current != baseline
        if changed and current is None:
            continue
        previous = merged.get(key) or (merged.get(promoted) if promoted is not None else None)
        if previous is not None and changed and incoming.updated_at < previous.updated_at:
            # Reconcile fields changed during this transaction against the admission baseline below
            incoming = replace(incoming, updated_at=previous.updated_at)
        candidate = incoming if previous is None else merge_peer_entry(previous, incoming)
        if changed:
            assert current is not None
            candidate = _retain_newer_peer_fields(candidate, baseline, current)
        if promoted is not None:
            merged.pop(promoted, None)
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


def _mailbox_position(raw: object) -> tuple[int, int, int] | None:
    """Order counters within each message box, putting positive counts before snapshots at the same PTS.

    Args:
        raw: Individual update, excluding channel recovery signals from the ordering.
    """
    pts = getattr(raw, "pts", None)
    if pts is not None and not isinstance(raw, types.UpdateChannelTooLong):
        return _channel_id_from_update(raw) or 0, pts, -(getattr(raw, "pts_count", None) or 0)
    if (qts := getattr(raw, "qts", None)) is not None:
        return -1, qts, -1
    return None


def _ordered_units(units: tuple[RawUpdateUnit, ...]) -> tuple[RawUpdateUnit, ...]:
    """Resolve local reordering within each independent message box before making recovery RPCs.

    Args:
        units: Original units in one updates container.
    """
    if len(units) < 2:
        return units
    latest: dict[int, tuple[int, int, int]] = {}
    for unit in units:
        position = _mailbox_position(unit.raw)
        if position is None:
            continue
        box = position[0]
        if (previous := latest.get(box)) is not None and previous > position:
            break
        latest[box] = position
    else:
        return units
    # Allocate per-update positions only when a mailbox actually needs reordering
    boxes: dict[int, list[tuple[int, int, int]]] = {}
    for index, unit in enumerate(units):
        position = _mailbox_position(unit.raw)
        if position is not None:
            boxes.setdefault(position[0], []).append((position[1], position[2], index))
    ordered = list(units)
    for sequence in boxes.values():
        if len(sequence) < 2:
            continue
        for (_, _, target), (_, _, source) in zip(sequence, sorted(sequence), strict=True):
            ordered[target] = units[source]
    return tuple(ordered)


def _short_message_peers(raw: types.UpdateShortMessage | types.UpdateShortChatMessage) -> Iterable[PeerKey]:
    """Find peers omitted from an abbreviated message, including forwarded and mentioned users.

    Args:
        raw: Abbreviated incoming or outgoing message.
    """
    if isinstance(raw, types.UpdateShortMessage):
        yield "user", raw.user_id
    else:
        yield "chat", raw.chat_id
        yield "user", raw.from_id
    if raw.via_bot_id:
        yield "user", raw.via_bot_id
    if isinstance(raw.fwd_from, types.MessageFwdHeader):
        for peer in (raw.fwd_from.from_id, raw.fwd_from.saved_from_id, raw.fwd_from.saved_from_peer):
            if (key := _raw_peer_key(peer)) is not None:
                yield key
    if (reply := _raw_peer_key(getattr(raw.reply_to, "reply_to_peer_id", None))) is not None:
        yield reply
    for entity in raw.entities or ():
        if isinstance(entity, types.MessageEntityMentionName):
            yield "user", entity.user_id


def _chat_version(raw: object) -> tuple[int, int] | None:
    """Extract basic group revisions without treating bot QTS or group calls as chat versions.

    Args:
        raw: Individual update.
    """
    if isinstance(
        raw,
        types.UpdateChatParticipantAdd
        | types.UpdateChatParticipantDelete
        | types.UpdateChatParticipantAdmin
        | types.UpdateChatParticipantRank,
    ):
        return raw.chat_id, raw.version
    if isinstance(raw, types.UpdateChatParticipants) and isinstance(raw.participants, types.ChatParticipants):
        return raw.participants.chat_id, raw.participants.version
    if isinstance(raw, types.UpdateChatDefaultBannedRights) and isinstance(raw.peer, types.PeerChat):
        return raw.peer.chat_id, raw.version
    return None


def _user_delta(raw: types.UpdateUserName | types.UpdateUserPhone) -> PeerCacheEntry:
    """Preserve unrelated peer fields when the server updates or clears names and phone numbers.

    Args:
        raw: Accepted partial user observation.
    """
    if isinstance(raw, types.UpdateUserPhone):
        return PeerCacheEntry(
            kind="user",
            id=raw.user_id,
            phone=raw.phone or None,
            raw={"_miniproto_replace_phone": True, "_miniproto_complete": False},
        )
    usernames = [item.username for item in raw.usernames if item.active and item.username]
    fields = {
        "_miniproto_replace_names": True,
        "_miniproto_complete": False,
        "first_name": raw.first_name or None,
        "last_name": raw.last_name or None,
        "usernames": usernames,
    }
    if title := " ".join(part for part in (raw.first_name, raw.last_name) if part):
        fields["title"] = title
    return PeerCacheEntry(kind="user", id=raw.user_id, username=usernames[0] if usernames else None, raw=fields)


def _rpc_channel_id(request: object) -> int | None:
    """Find the message box affected by an RPC, including wrapped requests and saved dialogs.

    Args:
        request: Original request or invocation envelope.
    """
    request = _innermost_request(request)
    if isinstance(request, functions.MessagesDeleteSavedHistory):
        # A saved dialog's peer is the original source, the mailbox belongs to the parent
        destination = request.parent_peer
    else:
        destination = getattr(request, "channel", None) or getattr(request, "peer", None)
    return getattr(destination, "channel_id", None)


def _channel_snapshots(request: object, result: object) -> tuple[tuple[int, int], ...]:
    """Read initial channel counters from RPC responses that describe a snapshot.

    Args:
        request: Original request, supplying the destination for history and topic queries.
        result: Decoded response carrying the channel states.
    """
    if isinstance(result, (types.MessagesDialogs, types.MessagesDialogsSlice, types.MessagesPeerDialogs)):
        return tuple(
            (dialog.peer.channel_id, dialog.pts)
            for dialog in result.dialogs
            if isinstance(dialog, types.Dialog) and isinstance(dialog.peer, types.PeerChannel) and dialog.pts
        )
    if isinstance(result, types.MessagesChatFull) and isinstance(result.full_chat, types.ChannelFull):
        return ((result.full_chat.id, result.full_chat.pts),)
    if isinstance(result, (types.MessagesChannelMessages, types.MessagesForumTopics)):
        channel_id = _rpc_channel_id(request)
        if channel_id is not None:
            return ((channel_id, result.pts),)
    return ()


def _iter_update_units(raw_update: object) -> tuple[RawUpdateUnit, ...]:
    """Expand short and container update envelopes into timestamp-associated units.

    Args:
        raw_update: Decoded Telegram update or envelope to expand.
    """
    if isinstance(raw_update, RawUpdateUnit):
        return (raw_update,)
    if isinstance(raw_update, types.UpdateShort):
        return (RawUpdateUnit(raw=raw_update.update, date=raw_update.date),)
    if isinstance(raw_update, (types.Updates, types.UpdatesCombined)):
        return tuple(RawUpdateUnit(raw=update, date=raw_update.date) for update in raw_update.updates)
    if isinstance(raw_update, (types.UpdateShortMessage, types.UpdateShortChatMessage, types.UpdateShortSentMessage)):
        return (RawUpdateUnit(raw=raw_update, date=raw_update.date),)
    return (RawUpdateUnit(raw=raw_update),)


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
    peer_id = raw.peer if isinstance(raw, types.UpdateMessageWidgetData) else getattr(raw, "peer_id", None)
    if peer_id is None:
        peer_id = getattr(getattr(raw, "message", None), "peer_id", None)
    if isinstance(peer_id, types.PeerChannel):
        return peer_id.channel_id
    return None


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


def _ordered_events(events: list[Update]) -> list[Update]:
    """Sort events by timestamp while preserving input order for equal timestamps.

    Args:
        events: Public updates to order by their datetime values.
    """
    events.sort(key=attrgetter("date"))
    return events


def _message_key(message: types.Message | types.MessageService) -> str:
    """Identify a message in its mailbox without constructing a public peer.

    Args:
        message: Live or recovered message whose identity must survive a restart.
    """
    kind, peer_id = _raw_peer_key(message.peer_id) or ("self", 0)
    return f"message|{kind}:{peer_id}|{message.id}"


def _raw_update_key(raw: object) -> str | None:
    """Identify immutable messages and zero-count PTS snapshots across recovery and restarts.

    Args:
        raw: Raw Telegram update/message from which identity attributes are read.
    """
    if isinstance(raw, types.UpdateShortMessage):
        return f"message|user:{raw.user_id}|{raw.id}"
    if isinstance(raw, types.UpdateShortChatMessage):
        return f"message|chat:{raw.chat_id}|{raw.id}"
    message = raw.message if isinstance(raw, (types.UpdateNewMessage, types.UpdateNewChannelMessage)) else raw
    if isinstance(message, (types.Message, types.MessageService)):
        return _message_key(message)
    encrypted = raw.message if isinstance(raw, types.UpdateNewEncryptedMessage) else raw
    if isinstance(encrypted, (types.EncryptedMessage, types.EncryptedMessageService)):
        return f"encrypted|{encrypted.chat_id}|{encrypted.random_id}"
    if getattr(raw, "pts", None) is not None and (_optional_int_attr(raw, "pts_count") or 0) == 0:
        # PTS does not identify zero-count events, retain their complete payload identity
        if isinstance(raw, TLObject):
            return f"{type(raw).__name__}|payload:{sha256(raw.serialize()).hexdigest()}"
        return None
    # Mutable notifications and repeated actions rely on SEQ, PTS and QTS, never a target ID
    return None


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
    level = logging.ERROR if outcome == "error" else logging.DEBUG
    if get_metrics_sink() is None and not _LOGGER.isEnabledFor(level):
        return
    duration_ms = (time.perf_counter() - started) * 1000
    record_metric(f"{event}.duration", duration_ms, unit="ms", attributes={"outcome": outcome})
    emit_event(_LOGGER, level, event, outcome=outcome, duration_ms=duration_ms, **fields)
