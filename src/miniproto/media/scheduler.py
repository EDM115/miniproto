"""Coordinate fair, byte-bounded media transfers per data centre, direction and optional group of clients."""

from __future__ import annotations

import asyncio
import itertools
import time
from bisect import insort_right
from collections import deque
from collections.abc import Callable
from dataclasses import dataclass, field
from operator import itemgetter
from typing import Literal

from miniproto.observability import get_metrics_sink, record_metric

type MediaDirection = Literal["download", "upload"]
type MediaPriority = Literal["foreground", "background"]
type MediaSizeClass = Literal["small", "large"]

MEDIA_SCHEDULER_UNIT = 64 * 1024
MEDIA_LARGE_FILE_THRESHOLD = 20 * 1024 * 1024
DEFAULT_DOWNLOAD_SMALL_LIMIT = 5
DEFAULT_DOWNLOAD_LARGE_LIMIT = 2
_BACKGROUND_GRANT_INTERVAL = 8


@dataclass(frozen=True, slots=True)
class MediaSchedulerSnapshot:
    """Snapshot of byte usage and transfer counts for one DC/direction scheduler.

    Attributes:
        max_bytes: Per-data-centre and direction byte ceiling in bytes.
        active_bytes: Charged bytes reserved by unreleased permits.
        queued_bytes: Charged bytes waiting for a permit.
        active_transfers: Transfers with at least one live permit.
        queued_transfers: Transfers with at least one queued acquire.
        grants: Total permits granted by this scheduler since creation.
        grants_by_transfer: Grant counts for currently registered or draining transfers, keyed by transfer identifier.
    """

    max_bytes: int
    active_bytes: int
    queued_bytes: int
    active_transfers: int
    queued_transfers: int
    grants: int
    grants_by_transfer: dict[str, int]


@dataclass(slots=True, eq=False)
class _Waiter:
    """A queued charged-byte request and the future that receives its permit.

    Attributes:
        charged_bytes: 64 KiB-rounded reservation size in bytes.
        priority: Scheduling priority for this individual acquire.
        queued_at: Monotonic enqueue timestamp used for wait metrics.
        future: Future completed with the resulting permit or cancelled on close.
        scheduler: Scheduler that currently owns this queued request.
        state: Transfer state that currently contains this queued request.
    """

    charged_bytes: int
    priority: MediaPriority
    queued_at: float
    future: asyncio.Future[MediaPermit]
    scheduler: _MediaScheduler
    state: _TransferState


@dataclass(slots=True, eq=False)
class _TransferState:
    """Private deficit-round-robin state for a single logical transfer.

    Attributes:
        transfer_id: Registry-generated identifier used for fairness metrics.
        size_class: Small or large operation-cap class.
        priority: Default request priority for this transfer.
        pending: FIFO acquire waiters not yet granted.
        active_permits: Number of unreleased permits.
        deficit_bytes: Accumulated 64 KiB scheduling quantum credit.
        closing: Whether new acquires are rejected and pending work is draining.
    """

    transfer_id: str
    size_class: MediaSizeClass
    priority: MediaPriority
    pending: deque[_Waiter] = field(default_factory=deque)
    active_permits: int = 0
    deficit_bytes: int = 0
    closing: bool = False


class MediaBudget:
    """Share a ceiling on in-flight media request bytes across clients on one event loop.

    Pass the same object to each participating client or scheduler registry. Every upload and download counts against both its own DC limit and this ceiling, including CDN requests. A queued request holds neither capacity nor an operation slot. The budget counts rounded wire requests, excluding source buffers, completed parts, and other process memory.

    Transfers compete by charged bytes within each priority. After eight foreground grants, background work gets the next opportunity. Small requests can use spare capacity until a larger request earns its turn, then capacity drains to admit it. A blocked DC never reserves capacity on another DC.

    Use one running loop while permits or queued requests exist. The budget can move to another loop after draining. Closing a client cancels only its own waiters. Live permits keep their charge until released.
    """

    def __init__(self, max_bytes: int) -> None:
        """Set the combined upload and download ceiling.

        Args:
            max_bytes: Maximum charged bytes across all participating clients, at least 64 KiB. Choose enough for the largest individual wire request rounded up to 64 KiB.

        Raises:
            ValueError: If the limit is not an integer of at least one scheduler unit.
        """
        if not isinstance(max_bytes, int) or max_bytes < MEDIA_SCHEDULER_UNIT:
            raise ValueError(f"max_bytes must be an integer of at least {MEDIA_SCHEDULER_UNIT} bytes")
        self._max_bytes = max_bytes
        self._active_bytes = 0
        self._loop: asyncio.AbstractEventLoop | None = None
        self._foreground_grants = 0
        self._clock = 0
        self._foreground: list[tuple[int, _Waiter]] = []
        self._background: list[tuple[int, _Waiter]] = []

    @property
    def max_bytes(self) -> int:
        """Return the shared ceiling in bytes."""
        return self._max_bytes

    @property
    def active_bytes(self) -> int:
        """Return the rounded charges of all unreleased permits."""
        return self._active_bytes

    @property
    def queued_bytes(self) -> int:
        """Return the rounded charges of requests waiting for either local or shared capacity."""
        return sum(waiter.charged_bytes for queue in (self._foreground, self._background) for _, head in queue for waiter in head.state.pending)  # fmt: skip

    def _check_loop(self) -> None:
        """Reject concurrent cross-loop use before touching a queue or a live permit."""
        loop = asyncio.get_running_loop()
        if self._loop is None:
            self._loop = loop
        elif self._loop is not loop:
            raise RuntimeError("an active media budget must be shared on the same event loop")

    def _can_grant(self, charge: int) -> bool:
        """Check loop ownership and whether the fast path would bypass any competitor.

        Args:
            charge: Rounded charge for one request.
        """
        if not isinstance(charge, int):
            raise ValueError("media request bytes must be an integer")
        if charge > self._max_bytes:
            raise ValueError(f"media request charge {charge} exceeds the shared byte limit {self._max_bytes}")
        self._check_loop()
        return not self._foreground and not self._background and self._active_bytes + charge <= self._max_bytes

    def _enqueue(self, waiter: _Waiter) -> None:
        """Assign a virtual finish time to one transfer's FIFO head, breaking ties in arrival order.

        Args:
            waiter: Newly exposed request in the transfer queue.
        """
        queue = self._foreground if waiter.priority == "foreground" else self._background
        finish = self._clock + waiter.charged_bytes
        if not queue or finish >= queue[-1][0]:
            queue.append((finish, waiter))
        else:
            insort_right(queue, (finish, waiter), key=itemgetter(0))

    def _discard(self, waiter: _Waiter) -> None:
        """Remove a cancelled queue head without retaining its transfer or future.

        Args:
            waiter: Cancelled FIFO head that no longer competes for admission.
        """
        queue = self._foreground if waiter.priority == "foreground" else self._background
        for index, (_, candidate) in enumerate(queue):
            if candidate is waiter:
                queue.pop(index)
                return

    def _next(self, available: int) -> _Waiter | None:
        """Take the earliest eligible finish time in the preferred priority, falling back to the other.

        Args:
            available: Uncharged shared capacity.
        """
        queues = (self._background, self._foreground) if self._foreground_grants >= _BACKGROUND_GRANT_INTERVAL else (self._foreground, self._background)  # fmt: skip
        blocked: set[_MediaScheduler] | None = None
        for queue in queues:
            for index, (finish, waiter) in enumerate(queue):
                # All later requests cost at least their finish time minus the current clock
                if finish > self._clock + available:
                    break
                scheduler = waiter.scheduler
                if waiter.future.done() or (blocked and scheduler in blocked):
                    continue
                state = waiter.state
                if not state.active_permits and not scheduler._has_transfer_slot(state.size_class):
                    continue
                if waiter.charged_bytes > scheduler.max_bytes - scheduler._active_bytes:
                    # Once this head is due, drain its DC while others keep using the shared capacity
                    if finish <= self._clock:
                        if blocked is None:
                            blocked = set()
                        blocked.add(scheduler)
                    continue
                if waiter.charged_bytes > available:
                    if finish <= self._clock:
                        return None
                    continue
                self._clock = max(self._clock, finish)
                queue.pop(index)
                return waiter
        return None

    def _dispatch(self) -> None:
        """Charge both limits in one step and wake only tasks that can start work."""
        available = self._max_bytes - self._active_bytes
        while (self._foreground or self._background) and available >= MEDIA_SCHEDULER_UNIT:
            waiter = self._next(available)
            if waiter is None:
                break
            scheduler = waiter.scheduler
            state = waiter.state
            state.pending.popleft()
            if state.pending:
                self._enqueue(state.pending[0])
            scheduler._queued_bytes -= waiter.charged_bytes
            available -= waiter.charged_bytes
            waiter.future.set_result(scheduler._grant(state, waiter.charged_bytes, waiter.priority, waiter.queued_at))
        if not self._active_bytes and not self._foreground and not self._background:
            self._loop = None
            self._clock = self._foreground_grants = 0


class MediaPermit:
    """A charged scheduler reservation that must eventually be released.

    Use as an async context manager or call :meth:`release`. The first release returns capacity, repeated releases do nothing. A live permit keeps its byte charge and transfer slot active after transfer closure until its owner releases it.
    """

    __slots__ = ("_charged_bytes", "_released", "_scheduler", "_state")

    def __init__(self, scheduler: _MediaScheduler, state: _TransferState, charged_bytes: int) -> None:
        """Bind a newly granted charge to its scheduler and transfer state.

        Args:
            scheduler: Private owner that accounts for release capacity.
            state: Registered transfer state whose live-permit count is updated.
            charged_bytes: Already rounded reservation size in bytes.
        """
        self._scheduler = scheduler
        self._state = state
        self._charged_bytes = charged_bytes
        self._released = False

    @property
    def charged_bytes(self) -> int:
        """Return the allocation rounded up to the scheduler unit."""
        return self._charged_bytes

    @property
    def released(self) -> bool:
        """Return whether this permit has already returned its allocation."""
        return self._released

    def release(self) -> None:
        """Return the allocation to the scheduler, subsequent calls do nothing."""
        if self._released:
            return
        if self._scheduler._budget is not None:
            self._scheduler._budget._check_loop()
        self._released = True
        self._scheduler._release(self._state, self._charged_bytes)

    async def __aenter__(self) -> MediaPermit:
        """Return this live permit for ``async with`` use."""
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, traceback: object | None
    ) -> None:
        """Release the reservation when an ``async with`` block exits.

        Args:
            exc_type: Exception type from the body, if any.
            exc: Exception instance from the body, if any.
            traceback: Traceback object from the body, if any.
        """
        del exc_type, exc, traceback
        self.release()


class _MediaScheduler:
    """Schedule one DC/direction using byte capacity and deficit round robin."""

    def __init__(
        self,
        *,
        dc_id: int,
        direction: MediaDirection,
        max_bytes: int,
        small_limit: int | None,
        large_limit: int | None,
        on_idle: Callable[[_MediaScheduler], None],
        budget: MediaBudget | None,
    ) -> None:
        """Initialise private queues, capacity limits, metrics and idle cleanup.

        Args:
            dc_id: Data-centre key shared only by this scheduler instance.
            direction: Upload or download key paired with ``dc_id``.
            max_bytes: Per-key charged-byte ceiling in bytes.
            small_limit: Maximum active small download transfers or no cap.
            large_limit: Maximum active large download transfers or no cap.
            on_idle: Callback used to evict this scheduler after complete drain.
            budget: Optional aggregate ceiling shared by multiple schedulers.
        """
        self.dc_id = dc_id
        self.direction = direction
        self.max_bytes = max_bytes
        self.small_limit = small_limit
        self.large_limit = large_limit
        self._on_idle = on_idle
        self._budget = budget
        self._states: list[_TransferState] = []
        self._cursor = 0
        self._last_granted_state: _TransferState | None = None
        self._active_bytes = 0
        self._active_transfers: dict[MediaSizeClass, int] = {"small": 0, "large": 0}
        self._queued_bytes = 0
        self._grants = 0
        self._grants_by_transfer: dict[str, int] = {}
        self._foreground_grants_since_background = 0

    @property
    def idle(self) -> bool:
        """Return whether no registered, active or queued transfer remains."""
        return not self._states and self._active_bytes == 0 and self._queued_bytes == 0

    def register(self, *, transfer_id: str, size_class: MediaSizeClass, priority: MediaPriority) -> _TransferState:
        """Register a transfer and return its private scheduling state.

        Args:
            transfer_id: Unique logical transfer identifier.
            size_class: Operation-cap class determined from total size.
            priority: Default priority used unless an acquire overrides it.
        """
        state = _TransferState(transfer_id=transfer_id, size_class=size_class, priority=priority)
        self._states.append(state)
        self._record_queue_state()
        record_metric(
            "media.scheduler.transfers_registered",
            1,
            attributes={
                "dc_id": self.dc_id,
                "direction": self.direction,
                "size_class": size_class,
                "priority": priority,
            },
        )
        return state

    async def acquire(
        self, state: _TransferState, requested_bytes: int, priority: MediaPriority | None = None
    ) -> MediaPermit:
        """Wait for and return a reservation for a charged request.

        Cancellation removes a still-queued request or releases a just-granted
        permit, so it cannot leak byte capacity.

        Args:
            state: Registered transfer requesting capacity.
            requested_bytes: Positive unrounded payload size in bytes.
            priority: Per-request priority, defaulting to the transfer priority.

        Raises:
            RuntimeError: If the transfer is closed or no longer registered.
            ValueError: If the request is non-positive, over capacity or has an invalid priority.
        """
        if state.closing or state not in self._states:
            raise RuntimeError("media transfer is closed")
        charged_bytes = _charged_bytes(requested_bytes)
        if charged_bytes > self.max_bytes:
            raise ValueError(f"media request charge {charged_bytes} exceeds the per-DC byte limit {self.max_bytes}")
        if priority is None:
            priority = state.priority
        elif priority not in {"foreground", "background"}:
            raise ValueError("media transfer priority must be foreground or background")
        budget = self._budget
        if (budget is None or budget._can_grant(charged_bytes)) and not self._queued_bytes and self._active_bytes + charged_bytes <= self.max_bytes and (state.active_permits or self._has_transfer_slot(state.size_class)):  # fmt: skip
            # With no competitor the same transfer receives every quantum until its request fits
            state.deficit_bytes = max(0, state.deficit_bytes + MEDIA_SCHEDULER_UNIT - charged_bytes)
            return self._grant(state, charged_bytes, priority)
        loop = asyncio.get_running_loop()
        waiter = _Waiter(
            charged_bytes=charged_bytes,
            priority=priority,
            queued_at=time.monotonic(),
            future=loop.create_future(),
            scheduler=self,
            state=state,
        )
        state.pending.append(waiter)
        self._queued_bytes += charged_bytes
        if budget is not None and len(state.pending) == 1:
            budget._enqueue(waiter)
        if get_metrics_sink() is not None:
            record_metric(
                "media.scheduler.queued_bytes",
                self._queued_bytes,
                unit="bytes",
                attributes={"dc_id": self.dc_id, "direction": self.direction},
            )
        self._dispatch()
        try:
            return await waiter.future
        except asyncio.CancelledError:
            removed = False
            if waiter.future.done() and not waiter.future.cancelled():
                waiter.future.result().release()
            else:
                if not waiter.future.done():
                    waiter.future.cancel()
                removed = waiter.scheduler._remove_waiter(waiter.state, waiter)
            record_metric(
                "media.scheduler.cancellations",
                1,
                attributes={"dc_id": waiter.scheduler.dc_id, "direction": waiter.scheduler.direction},
            )
            if removed:
                waiter.scheduler._dispatch()
            raise

    def move_pending(self, state: _TransferState, target: _MediaScheduler, target_state: _TransferState) -> None:
        """Move queued waiters during a transfer rebind without changing order.

        Args:
            state: Closing source transfer state.
            target: Newly bound scheduler receiving queued charges.
            target_state: Registered destination transfer state.
        """
        while state.pending:
            waiter = state.pending.popleft()
            self._queued_bytes -= waiter.charged_bytes
            waiter.scheduler = target
            waiter.state = target_state
            target_state.pending.append(waiter)
            target._queued_bytes += waiter.charged_bytes
        state.closing = True
        self._remove_if_drained(state)
        self._record_queue_state()
        target._record_queue_state()
        if target_state.pending:
            target._dispatch()

    def unregister(self, state: _TransferState, *, dispatch: bool = True) -> None:
        """Close a transfer, cancel pending waiters and retain live permits.

        Args:
            state: Transfer state to close. Its live permits remain charged until
                their owners release them.
            dispatch: Whether to resume other queues immediately or defer until registry closure finishes.
        """
        state.closing = True
        pending = bool(state.pending)
        if self._budget is not None and pending:
            self._budget._discard(state.pending[0])
        while state.pending:
            waiter = state.pending.popleft()
            self._queued_bytes -= waiter.charged_bytes
            waiter.future.cancel()
        self._remove_if_drained(state)
        self._record_queue_state()
        if dispatch and pending:
            self._dispatch()

    def close(self) -> None:
        """Close every registered transfer and cancel its pending requests."""
        for state in tuple(self._states):
            self.unregister(state, dispatch=False)

    def configure_limits(self, *, small_limit: int | None, large_limit: int | None) -> None:
        """Replace operation limits and promptly dispatch newly unblocked work.

        Args:
            small_limit: Active small-transfer cap or ``None`` for no cap.
            large_limit: Active large-transfer cap or ``None`` for no cap.
        """
        self.small_limit = small_limit
        self.large_limit = large_limit
        record_metric(
            "media.scheduler.effective_small_limit",
            small_limit or 0,
            attributes={"dc_id": self.dc_id, "direction": self.direction},
        )
        record_metric(
            "media.scheduler.effective_large_limit",
            large_limit or 0,
            attributes={"dc_id": self.dc_id, "direction": self.direction},
        )
        if self._queued_bytes and self._budget is None:
            self._dispatch()

    def snapshot(self) -> MediaSchedulerSnapshot:
        """Return a snapshot of capacity, queues and copied grant counts."""
        queued_transfers = sum(bool(state.pending) for state in self._states)
        active_transfers = sum(self._active_transfers.values())
        return MediaSchedulerSnapshot(
            max_bytes=self.max_bytes,
            active_bytes=self._active_bytes,
            queued_bytes=self._queued_bytes,
            active_transfers=active_transfers,
            queued_transfers=queued_transfers,
            grants=self._grants,
            grants_by_transfer=dict(self._grants_by_transfer),
        )

    def _dispatch(self) -> None:
        """Grant work until no eligible request fits current limits."""
        if self._budget is not None:
            self._budget._dispatch()
            return
        while self._queued_bytes and self.max_bytes - self._active_bytes >= MEDIA_SCHEDULER_UNIT:
            if not self._grant_one():
                break

    def _grant_one(self) -> bool:
        """Skip complete deficit rounds and grant the first eligible FIFO head in the winning round."""
        preferred = "background" if self._foreground_grants_since_background >= _BACKGROUND_GRANT_INTERVAL else "foreground"  # fmt: skip
        priority: MediaPriority | None = None
        count = len(self._states)
        start = self._cursor if self._last_granted_state is None else self._states.index(self._last_granted_state) + 1
        eligible: list[_TransferState] = []
        winner = 0
        credit = 0
        available = self.max_bytes - self._active_bytes
        for step in range(count):
            state = self._states[(start + step) % count]
            queue = state.pending
            # A cancelled acquire normally removes itself. A release can run before it resumes
            while queue and queue[0].future.done():
                self._queued_bytes -= queue.popleft().charged_bytes
                self._record_queue_state()
            if not queue or state.closing:
                continue
            head = queue[0]
            if head.charged_bytes > available or (not state.active_permits and not self._has_transfer_slot(state.size_class)):  # fmt: skip
                continue
            if head.priority != priority:
                if priority == preferred:
                    continue
                # A preferred eligible head supersedes every fallback candidate, regardless of charge
                priority = head.priority
                eligible.clear()
            needed = head.charged_bytes - state.deficit_bytes
            if needed < MEDIA_SCHEDULER_UNIT:
                needed = MEDIA_SCHEDULER_UNIT
            if not eligible or needed < credit:
                winner = len(eligible)
                credit = needed
            eligible.append(state)
            if credit == MEDIA_SCHEDULER_UNIT and priority == preferred:
                break
        if not eligible:
            return False
        # Every eligible head gets all preceding rounds. The winning round stops at its first grant
        for index, state in enumerate(eligible):
            state.deficit_bytes += credit if index <= winner else credit - MEDIA_SCHEDULER_UNIT
        state = eligible[winner]
        waiter = state.pending.popleft()
        state.deficit_bytes -= waiter.charged_bytes
        self._queued_bytes -= waiter.charged_bytes
        waiter.future.set_result(self._grant(state, waiter.charged_bytes, waiter.priority, waiter.queued_at))
        return True

    def _grant(self, state: _TransferState, charge: int, priority: MediaPriority, queued_at: float | None = None) -> MediaPermit:  # fmt: skip
        """Charge one permit and advance the rotation for both queued and immediate requests.

        Args:
            state: Transfer receiving the permit.
            charge: Rounded byte cost of this permit.
            priority: Effective request priority.
            queued_at: Monotonic time when a blocked acquire joined the queue.
        """
        if not state.active_permits:
            self._active_transfers[state.size_class] += 1
        state.active_permits += 1
        self._active_bytes += charge
        if self._budget is not None:
            self._budget._active_bytes += charge
            self._budget._foreground_grants = 0 if priority == "background" else self._budget._foreground_grants + 1
        self._last_granted_state = state
        self._grants += 1
        self._grants_by_transfer[state.transfer_id] = self._grants_by_transfer.get(state.transfer_id, 0) + 1
        if priority == "background":
            self._foreground_grants_since_background = 0
        else:
            self._foreground_grants_since_background += 1
        if get_metrics_sink() is not None:
            wait_s = 0.0 if queued_at is None else max(0.0, time.monotonic() - queued_at)
            attributes = {"dc_id": self.dc_id, "direction": self.direction, "priority": priority, "size_class": state.size_class}  # fmt: skip
            record_metric("media.scheduler.wait_seconds", wait_s, unit="s", attributes=attributes)
            record_metric("media.scheduler.grants", 1, attributes={**attributes, "transfer_id": state.transfer_id})
            self._record_queue_state()
        return MediaPermit(self, state, charge)

    def _has_transfer_slot(self, size_class: MediaSizeClass) -> bool:
        """Return whether another transfer of ``size_class`` may become active.

        Args:
            size_class: Small or large class whose active-transfer cap is checked.
        """
        limit = self.small_limit if size_class == "small" else self.large_limit
        return limit is None or self._active_transfers[size_class] < limit

    def _release(self, state: _TransferState, charged_bytes: int) -> None:
        """Return capacity from a permit and dispatch any work it unblocks.

        Args:
            state: Transfer state whose live permit count is decremented.
            charged_bytes: Charged reservation to remove from active-byte usage.
        """
        if state.active_permits <= 0:
            return
        state.active_permits -= 1
        if not state.active_permits:
            self._active_transfers[state.size_class] -= 1
        self._active_bytes = max(0, self._active_bytes - charged_bytes)
        if self._budget is not None:
            self._budget._active_bytes -= charged_bytes
        if get_metrics_sink() is not None:
            record_metric(
                "media.scheduler.active_bytes",
                self._active_bytes,
                unit="bytes",
                attributes={"dc_id": self.dc_id, "direction": self.direction},
            )
        if state.closing:
            self._remove_if_drained(state)
        if self._queued_bytes or self._budget is not None:
            self._dispatch()

    def _remove_waiter(self, state: _TransferState, waiter: _Waiter) -> bool:
        """Remove one cancelled waiter and report whether it was still queued.

        Args:
            state: Transfer queue that might still contain the waiter.
            waiter: Specific acquire request cancelled by its caller.
        """
        shared_head = self._budget is not None and bool(state.pending) and state.pending[0] is waiter
        try:
            state.pending.remove(waiter)
        except ValueError:
            return False
        self._queued_bytes = max(0, self._queued_bytes - waiter.charged_bytes)
        if self._budget is not None and shared_head:
            self._budget._discard(waiter)
            if state.pending:
                self._budget._enqueue(state.pending[0])
        self._record_queue_state()
        self._remove_if_drained(state)
        return True

    def _remove_if_drained(self, state: _TransferState) -> None:
        """Forget a closed transfer once it has no pending or active work.

        Args:
            state: Closing transfer whose queues and live permits are inspected.
        """
        if not state.closing or state.pending or state.active_permits:
            return
        try:
            index = self._states.index(state)
        except ValueError:
            return
        self._states.pop(index)
        self._grants_by_transfer.pop(state.transfer_id, None)
        if self._last_granted_state is state:
            self._last_granted_state = None
            self._cursor = index
        if self._states:
            self._cursor %= len(self._states)
        else:
            self._cursor = 0
        if self.idle:
            self._on_idle(self)

    def _record_queue_state(self) -> None:
        """Publish current aggregate queue and active-byte metrics."""
        if get_metrics_sink() is None:
            return
        record_metric(
            "media.scheduler.queued_transfers",
            sum(bool(state.pending) for state in self._states),
            attributes={"dc_id": self.dc_id, "direction": self.direction},
        )
        record_metric(
            "media.scheduler.queued_bytes",
            self._queued_bytes,
            unit="bytes",
            attributes={"dc_id": self.dc_id, "direction": self.direction},
        )
        record_metric(
            "media.scheduler.active_bytes",
            self._active_bytes,
            unit="bytes",
            attributes={"dc_id": self.dc_id, "direction": self.direction},
        )


class MediaTransfer:
    """A caller-owned transfer registration that can acquire fair media permits."""

    def __init__(
        self,
        registry: MediaSchedulerRegistry,
        *,
        transfer_id: str,
        dc_id: int,
        direction: MediaDirection,
        total_size: int | None,
        priority: MediaPriority,
    ) -> None:
        """Register this transfer using its direction, priority and size class.

        Args:
            registry: Registry that owns the selected scheduler.
            transfer_id: Unique registry-generated transfer name.
            dc_id: Initial data-centre binding.
            direction: Upload or download scheduler direction.
            total_size: Known total bytes. Sizes of at least 20 MiB and ``None`` classify as large.
            priority: Default foreground or background request priority.
        """
        self._registry = registry
        self.transfer_id = transfer_id
        self.dc_id = dc_id
        self.direction = direction
        self.total_size = total_size
        self.priority = priority
        self.size_class: MediaSizeClass = (
            "large" if total_size is None or total_size >= MEDIA_LARGE_FILE_THRESHOLD else "small"
        )
        self._scheduler = registry._get_scheduler(dc_id, direction)
        self._state = self._scheduler.register(
            transfer_id=self.transfer_id, size_class=self.size_class, priority=self.priority
        )
        self._bindings: list[tuple[_MediaScheduler, _TransferState]] = [(self._scheduler, self._state)]
        self._closed = False

    @property
    def scheduler_snapshot(self) -> MediaSchedulerSnapshot:
        """Return current metrics for this transfer's currently bound scheduler."""
        return self._scheduler.snapshot()

    async def acquire(self, requested_bytes: int, *, priority: MediaPriority | None = None) -> MediaPermit:
        """Acquire a charged byte reservation, optionally overriding request priority.

        Args:
            requested_bytes: Positive payload size charged in 64 KiB units.
            priority: Per-request foreground/background override, if needed.

        Raises:
            RuntimeError: If this transfer has been closed or its shared budget is active on another event loop.
            ValueError: If ``priority`` is invalid, ``requested_bytes`` is non-positive or its rounded charge exceeds the per-DC or shared byte limit.
        """
        if self._closed:
            raise RuntimeError("media transfer is closed")
        return await self._scheduler.acquire(self._state, requested_bytes, priority)

    async def rebind(self, dc_id: int) -> None:
        """Move queued and future requests to ``dc_id`` while live permits drain in place.

        Args:
            dc_id: Destination data-centre identifier.

        Raises:
            RuntimeError: If this transfer has been closed.
        """
        if self._closed or self._state.closing:
            raise RuntimeError("media transfer is closed")
        if dc_id == self.dc_id:
            return
        old_scheduler = self._scheduler
        old_state = self._state
        if old_scheduler._budget is not None and old_state.pending:
            old_scheduler._budget._check_loop()
        new_scheduler = self._registry._get_scheduler(dc_id, self.direction)
        new_state = new_scheduler.register(
            transfer_id=self.transfer_id, size_class=self.size_class, priority=self.priority
        )
        old_scheduler.move_pending(old_state, new_scheduler, new_state)
        self.dc_id = dc_id
        self._scheduler = new_scheduler
        self._state = new_state
        self._bindings.append((new_scheduler, new_state))
        record_metric(
            "media.scheduler.transfer_rebinds", 1, attributes={"direction": self.direction, "target_dc_id": dc_id}
        )

    async def close(self) -> None:
        """Cancel queued acquires and reject new ones, leaving live permits charged until release."""
        if self._closed:
            return
        if self._scheduler._budget is not None and self._state.pending:
            self._scheduler._budget._check_loop()
        self._closed = True
        for scheduler, state in self._bindings:
            scheduler.unregister(state)


class MediaSchedulerRegistry:
    """Own lazy per-DC schedulers and create lifecycle-managed media transfers."""

    def __init__(
        self,
        *,
        download_max_bytes: int,
        upload_max_bytes: int,
        download_small_limit: int = DEFAULT_DOWNLOAD_SMALL_LIMIT,
        download_large_limit: int = DEFAULT_DOWNLOAD_LARGE_LIMIT,
        budget: MediaBudget | None = None,
    ) -> None:
        """Configure byte caps and download operation limits.

        Args:
            download_max_bytes: Per-DC download charged-byte ceiling in bytes.
            upload_max_bytes: Per-DC upload charged-byte ceiling in bytes.
            download_small_limit: Concurrent small download-transfer cap.
            download_large_limit: Concurrent large download-transfer cap.
            budget: Optional aggregate ceiling shared across DCs, directions and other registries on this loop.

        Raises:
            TypeError: If the optional budget is not a MediaBudget instance.
            ValueError: If a byte cap is below one scheduler unit or an
                operation limit is not positive.
        """
        _validate_limit("download_max_bytes", download_max_bytes)
        _validate_limit("upload_max_bytes", upload_max_bytes)
        _validate_operation_limit("download_small_limit", download_small_limit)
        _validate_operation_limit("download_large_limit", download_large_limit)
        if budget is not None and not isinstance(budget, MediaBudget):
            raise TypeError("budget must be a MediaBudget or None")
        self._budget = budget
        self.download_max_bytes = download_max_bytes
        self.upload_max_bytes = upload_max_bytes
        self.download_small_limit = download_small_limit
        self.download_large_limit = download_large_limit
        self._schedulers: dict[tuple[int, MediaDirection], _MediaScheduler] = {}
        self._ids = itertools.count(1)
        record_metric("media.scheduler.configured_download_bytes", download_max_bytes, unit="bytes")
        record_metric("media.scheduler.configured_upload_bytes", upload_max_bytes, unit="bytes")

    @property
    def scheduler_count(self) -> int:
        """Return the number of lazily created schedulers currently retained."""
        return len(self._schedulers)

    def open_transfer(
        self, *, dc_id: int, direction: MediaDirection, total_size: int | None, priority: MediaPriority = "foreground"
    ) -> MediaTransfer:
        """Open a transfer with foreground priority by default.

        Args:
            dc_id: Positive Telegram data-centre identifier.
            direction: Whether requests upload or download.
            total_size: Known size or ``None`` to conservatively classify it as large.
            priority: ``foreground`` by default, eligible background requests get preference after eight foreground grants.

        Raises:
            ValueError: If the DC, direction, size or priority is invalid.
        """
        if dc_id <= 0:
            raise ValueError("media transfer dc_id must be positive")
        if direction not in {"download", "upload"}:
            raise ValueError("media transfer direction must be download or upload")
        if total_size is not None and total_size < 0:
            raise ValueError("media transfer total_size must not be negative")
        if priority not in {"foreground", "background"}:
            raise ValueError("media transfer priority must be foreground or background")
        transfer_id = f"{direction}-{next(self._ids)}"
        return MediaTransfer(
            self, transfer_id=transfer_id, dc_id=dc_id, direction=direction, total_size=total_size, priority=priority
        )

    def configure_download_limits(self, *, small_limit: int, large_limit: int) -> None:
        """Update limits for future and existing download schedulers.

        Args:
            small_limit: Positive concurrent small-download transfer cap.
            large_limit: Positive concurrent large-download transfer cap.

        Raises:
            ValueError: If either concurrent-transfer limit is not positive.
        """
        _validate_operation_limit("small_limit", small_limit)
        _validate_operation_limit("large_limit", large_limit)
        budget = self._pending_budget()
        self.download_small_limit = small_limit
        self.download_large_limit = large_limit
        for (_dc_id, direction), scheduler in self._schedulers.items():
            if direction == "download":
                scheduler.configure_limits(small_limit=small_limit, large_limit=large_limit)
        if budget is not None:
            budget._dispatch()

    async def close(self) -> None:
        """Cancel this registry's queues, retaining DC charges and operation slots until live permits drain."""
        budget = self._pending_budget()
        for scheduler in tuple(self._schedulers.values()):
            scheduler.close()
        if budget is not None:
            budget._dispatch()

    def _pending_budget(self) -> MediaBudget | None:
        """Check loop ownership before changing queues and dispatch once all affected DCs have been updated."""
        budget = self._budget
        if budget is None or not any(scheduler._queued_bytes for scheduler in self._schedulers.values()):
            return None
        budget._check_loop()
        return budget

    def _get_scheduler(self, dc_id: int, direction: MediaDirection) -> _MediaScheduler:
        """Return the lazy scheduler for a DC/direction pair.

        Args:
            dc_id: Data-centre component of the scheduler key.
            direction: Upload or download component of the scheduler key.
        """
        key = (dc_id, direction)
        scheduler = self._schedulers.get(key)
        if scheduler is not None:
            return scheduler

        def remove_if_idle(candidate: _MediaScheduler) -> None:
            """Evict this exact scheduler only after it becomes fully idle.

            Args:
                candidate: Scheduler that notified the registry about idleness.
            """
            if candidate.idle and self._schedulers.get(key) is candidate:
                self._schedulers.pop(key, None)

        scheduler = _MediaScheduler(
            dc_id=dc_id,
            direction=direction,
            max_bytes=self.download_max_bytes if direction == "download" else self.upload_max_bytes,
            small_limit=self.download_small_limit if direction == "download" else None,
            large_limit=self.download_large_limit if direction == "download" else None,
            on_idle=remove_if_idle,
            budget=self._budget,
        )
        self._schedulers[key] = scheduler
        return scheduler


def _charged_bytes(requested_bytes: int) -> int:
    """Round a positive request up to a multiple of the 64 KiB scheduler unit.

    Args:
        requested_bytes: Positive unrounded payload size in bytes.

    Raises:
        ValueError: If ``requested_bytes`` is not positive.
    """
    if requested_bytes <= 0:
        raise ValueError("media request bytes must be positive")
    return ((requested_bytes + MEDIA_SCHEDULER_UNIT - 1) // MEDIA_SCHEDULER_UNIT) * MEDIA_SCHEDULER_UNIT


def _validate_limit(name: str, value: int) -> None:
    """Require a byte limit large enough to hold one charged request.

    Args:
        name: User-facing configuration field name for errors.
        value: Candidate byte limit in bytes.
    """
    if value < MEDIA_SCHEDULER_UNIT:
        raise ValueError(f"{name} must be at least {MEDIA_SCHEDULER_UNIT} bytes")


def _validate_operation_limit(name: str, value: int) -> None:
    """Require a positive concurrent-transfer limit.

    Args:
        name: User-facing configuration field name for errors.
        value: Candidate concurrent-transfer operation cap.
    """
    if value <= 0:
        raise ValueError(f"{name} must be positive")


__all__ = [
    "DEFAULT_DOWNLOAD_LARGE_LIMIT",
    "DEFAULT_DOWNLOAD_SMALL_LIMIT",
    "MEDIA_LARGE_FILE_THRESHOLD",
    "MEDIA_SCHEDULER_UNIT",
    "MediaBudget",
    "MediaDirection",
    "MediaPermit",
    "MediaPriority",
    "MediaSchedulerRegistry",
    "MediaSchedulerSnapshot",
    "MediaSizeClass",
    "MediaTransfer",
]
