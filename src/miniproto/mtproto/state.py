"""Mutable MTProto session state for IDs, sequencing, replay checks and acknowledgements."""

from __future__ import annotations

import secrets
import time
from collections import OrderedDict
from collections.abc import Collection, Iterable, Iterator
from dataclasses import dataclass, field
from heapq import heapify, heappop, heappush

from miniproto.crypto.mtproto import auth_key_id
from miniproto.errors import ProtocolValidationError

MAX_SERVER_MSG_ID_FUTURE_SKEW = 30
MAX_SERVER_MSG_ID_PAST_SKEW = 300
_SERVER_MSG_ID_PARITY = 1


def _next_client_msg_id(now: float, last_msg_id: int) -> int:
    """Allocate a four-aligned client ID with a nonzero fractional timestamp.

    Args:
        now: Current Unix timestamp adjusted to server time.
        last_msg_id: Most recently allocated ID, or zero for a fresh session.
    """
    candidate = int(now * 2**32) & ~3
    if candidate <= last_msg_id:
        candidate = last_msg_id + 4
    # Both the clock and a monotonic increment can land exactly on a second
    if not candidate & 0xFFFFFFFF:
        candidate += 4
    return candidate


class _IncomingReplayWindow(Collection[int]):
    """Keep the retained snapshot and staged replay floor for one synchronous validation pass."""

    __slots__ = ("_minimum", "_retained_count", "_staged")

    def __init__(self, retained_count: int, minimum: int | None) -> None:
        """Snapshot retained replay bounds before staging new IDs.

        Args:
            retained_count: Number of retained message IDs.
            minimum: Smallest retained message ID.
        """
        self._retained_count = retained_count
        self._minimum = minimum
        self._staged: set[int] = set()

    def __contains__(self, msg_id: object) -> bool:
        """Return whether this transaction has staged an ID.

        Args:
            msg_id: Candidate ID checked against the staged set.
        """
        return msg_id in self._staged

    def __iter__(self) -> Iterator[int]:
        """Iterate the IDs staged by this transaction."""
        return iter(self._staged)

    def __len__(self) -> int:
        """Return the number of distinct staged IDs."""
        return len(self._staged)

    def add(self, msg_id: int) -> None:
        """Stage one validated ID without re-enumerating the earlier candidates.

        Args:
            msg_id: Validated ID contributing to provisional replay bounds.
        """
        self._staged.add(msg_id)
        if self._minimum is None or msg_id < self._minimum:
            self._minimum = msg_id


@dataclass(slots=True)
class MTProtoState:
    """Track one authorization key's MTProto session, timing and acknowledgement state.

    Attributes:
        auth_key: Required 256-byte MTProto authorization key.
        server_salt: Current masked 64-bit server salt, defaulting to ``0``.
        session_id: Current random 64-bit session ID.
        time_offset: Server-time offset applied while allocating message IDs.
        duplicate_window: Maximum retained incoming IDs, defaulting to ``8192``.
        _last_msg_id: Last locally allocated message ID used to preserve monotonicity.
        _content_related_count: Count used to allocate content-related sequence numbers.
        _seen_msg_ids: Retained incoming IDs and receipt-status bytes used for replay checks and status replies.
        _pending_acks: Incoming content-related IDs awaiting acknowledgement.
        _time_trusted: Whether an accepted incoming ID has established server time.
    """

    auth_key: bytes = field(repr=False)
    server_salt: int = 0
    session_id: int = field(default_factory=lambda: secrets.randbits(64))
    time_offset: float = 0.0
    duplicate_window: int = 8192
    _last_msg_id: int = 0
    _content_related_count: int = 0
    _seen_msg_ids: dict[int, int] = field(default_factory=dict)
    _seen_heap: list[int] = field(default_factory=list, init=False, repr=False)
    _newest_seen_id: int = field(init=False, repr=False)
    _pending_acks: OrderedDict[int, float] = field(default_factory=OrderedDict)
    _time_trusted: bool = False
    _wall_clock_origin: float = field(init=False, repr=False)

    def __post_init__(self) -> None:
        """Normalize fixed-width fields and validate construction invariants.

        Raises:
            ValueError: If the authorization key is not 256 bytes or the duplicate window is nonpositive.
        """
        self._wall_clock_origin = time.time() - time.monotonic()
        self._seen_heap = list(self._seen_msg_ids)
        heapify(self._seen_heap)
        self._newest_seen_id = max(self._seen_heap, default=0)
        self.auth_key = bytes(self.auth_key)
        if len(self.auth_key) != 256:
            raise ValueError("MTProto auth_key must be 256 bytes")
        self.server_salt &= 0xFFFFFFFFFFFFFFFF
        self.session_id &= 0xFFFFFFFFFFFFFFFF
        if self.duplicate_window <= 0:
            raise ValueError("duplicate_window must be positive")

    @property
    def auth_key_id(self) -> bytes:
        """Return the MTProto auth-key fingerprint derived from the session key."""
        return auth_key_id(self.auth_key)

    def reset_session(self) -> None:
        """Start a fresh MTProto session while preserving the authorization key, clock and salt."""
        self.session_id = secrets.randbits(64)
        self._last_msg_id = 0
        self._content_related_count = 0
        self._seen_msg_ids.clear()
        self._seen_heap.clear()
        self._newest_seen_id = 0
        self._pending_acks.clear()

    def _wall_time(self) -> float:
        """Advance the initial wall-clock reading using elapsed monotonic time."""
        return self._wall_clock_origin + time.monotonic()

    def next_msg_id(self) -> int:
        """Allocate a strictly increasing client MTProto message ID.

        Returns:
            Timestamp-derived message ID divisible by four, at least four greater than the previous ID.
        """
        self._last_msg_id = _next_client_msg_id(self._wall_time() + self.time_offset, self._last_msg_id)
        return self._last_msg_id

    def next_seq_no(self, *, content_related: bool) -> int:
        """Allocate the next MTProto sequence number.

        Args:
            content_related: Whether this message advances the content-related counter.

        Returns:
            Even non-content or odd content-related sequence number.
        """
        seq_no = self._content_related_count * 2 + (1 if content_related else 0)
        if content_related:
            self._content_related_count += 1
        return seq_no

    def observe_server_msg_id(self, msg_id: int) -> None:
        """Update the time offset from the timestamp carried by a server message ID.

        Args:
            msg_id: Server-generated MTProto message ID.
        """
        if msg_id >> 32 > 0:
            self.time_offset = msg_id / 2**32 - self._wall_time()

    @property
    def time_trusted(self) -> bool:
        """Return whether an accepted incoming message has established the session clock."""
        return self._time_trusted

    def _incoming_replay_window(self) -> _IncomingReplayWindow:
        """Snapshot replay bounds after collection, before validation runs without yielding."""
        return _IncomingReplayWindow(len(self._seen_heap), self._seen_heap[0] if self._seen_heap else None)

    def validate_incoming(
        self,
        msg_id: int,
        *,
        session_id: int,
        now: float | None = None,
        provisional_time_offset: float | None = None,
        provisional_seen_msg_ids: Collection[int] = (),
        allow_duplicate: bool = False,
        check_time: bool = True,
    ) -> bool:
        """Validate an incoming envelope before permanently recording it.

        Args:
            msg_id: Server-generated message ID to validate.
            session_id: Envelope session ID, which must match this state.
            now: Optional wall-clock time for deterministic validation.
            provisional_time_offset: Optional transactional offset to use for time-window checks.
            provisional_seen_msg_ids: Additional IDs already staged in the current transaction.
            check_time: Enforce the timestamp window for ordinary messages.
            allow_duplicate: Return ``False`` for a retained ID after validating its other envelope fields.

        Returns:
            ``True`` for a fresh ID or ``False`` for an explicitly allowed retained duplicate.

        Raises:
            ProtocolValidationError: If session, parity, duplicate, replay-window or trusted time checks fail.
        """
        if session_id != self.session_id:
            raise ProtocolValidationError("session_id", context={"msg_id": msg_id})
        if msg_id & 1 != _SERVER_MSG_ID_PARITY:
            raise ProtocolValidationError("msg_id_parity", context={"msg_id": msg_id})
        duplicate = msg_id in self._seen_msg_ids
        if (duplicate and not allow_duplicate) or msg_id in provisional_seen_msg_ids:
            raise ProtocolValidationError("duplicate_msg_id", context={"msg_id": msg_id})
        if not duplicate:
            if not provisional_seen_msg_ids:
                replay_count = len(self._seen_heap)
                replay_floor = self._seen_heap[0] if self._seen_heap else None
            elif isinstance(provisional_seen_msg_ids, _IncomingReplayWindow):
                replay_count = provisional_seen_msg_ids._retained_count + len(provisional_seen_msg_ids)
                replay_floor = provisional_seen_msg_ids._minimum
            else:
                replay_count = len(self._seen_msg_ids) + len(provisional_seen_msg_ids)
                replay_floor = (
                    min((*self._seen_heap[:1], *provisional_seen_msg_ids), default=None)
                    if replay_count >= self.duplicate_window
                    else None
                )
            if replay_count >= self.duplicate_window and replay_floor is not None and msg_id <= replay_floor:
                raise ProtocolValidationError("replay_floor", context={"msg_id": msg_id})
        if check_time and (self._time_trusted or provisional_time_offset is not None):
            offset = self.time_offset if provisional_time_offset is None else provisional_time_offset
            current_time = (self._wall_time() if now is None else now) + offset
            server_time = msg_id / 2**32
            if server_time > current_time + MAX_SERVER_MSG_ID_FUTURE_SKEW:
                raise ProtocolValidationError("msg_id_future", context={"msg_id": msg_id})
            if server_time < current_time - MAX_SERVER_MSG_ID_PAST_SKEW:
                raise ProtocolValidationError("msg_id_past", context={"msg_id": msg_id})
        return not duplicate

    def commit_incoming(self, msg_id: int, *, content_related: bool = True, now: float | None = None) -> None:
        """Permanently record an already validated incoming message.

        Args:
            msg_id: Validated server message ID.
            content_related: Queue an acknowledgement when ``True`` (the default).
            now: Optional wall-clock time used when initially trusting the server clock.
        """
        self._commit_incoming_batch(((msg_id, content_related),), now=now)

    def _commit_incoming_batch(self, messages: Iterable[tuple[int, bool]], *, now: float | None = None) -> None:
        """Record unique validated IDs in traversal order and evict the lowest IDs once per batch.

        Args:
            messages: Validated message IDs paired with their acknowledgement requirement, in traversal order.
            now: Optional wall-clock time used when initially trusting the server clock.
        """
        ack_time = None
        for msg_id, content_related in messages:
            if msg_id not in self._seen_msg_ids:
                # Eviction always removes the smallest ID, so the maximum survives until reset
                if not self._seen_heap or msg_id > self._newest_seen_id:
                    self._newest_seen_id = msg_id
                heappush(self._seen_heap, msg_id)
            self._seen_msg_ids[msg_id] = 4 if content_related else 20
            if content_related:
                if ack_time is None:
                    ack_time = time.monotonic()
                self._pending_acks.setdefault(msg_id, ack_time)
            if not self._time_trusted:
                if msg_id >> 32 > 0:
                    self.time_offset = msg_id / 2**32 - (self._wall_time() if now is None else now)
                self._time_trusted = True
        while len(self._seen_heap) > self.duplicate_window:
            del self._seen_msg_ids[heappop(self._seen_heap)]

    def record_incoming(self, msg_id: int, *, content_related: bool = True) -> bool:
        """Record a server message unless it is already known, without envelope validation.

        Args:
            msg_id: Server message ID.
            content_related: Queue an acknowledgement when ``True`` (the default).

        Returns:
            ``True`` for a newly recorded ID, otherwise ``False``.
        """
        if msg_id in self._seen_msg_ids or (
            len(self._seen_heap) >= self.duplicate_window and msg_id <= self._seen_heap[0]
        ):
            return False
        self.commit_incoming(msg_id, content_related=content_related)
        return True

    def queue_ack(self, msg_id: int) -> None:
        """Queue one message ID for a future ``msgs_ack`` body.

        Args:
            msg_id: Server message ID to acknowledge.
        """
        self._pending_acks.setdefault(msg_id, time.monotonic())

    def has_received(self, msg_id: int) -> bool:
        """Return whether this session still has a receipt for the given server message.

        Args:
            msg_id: Server-generated message identifier.
        """
        return msg_id in self._seen_msg_ids

    def message_statuses(self, msg_ids: tuple[int, ...]) -> bytes:
        """Describe received IDs and unknown IDs relative to the bounded receive window.

        Args:
            msg_ids: IDs in the order required by a ``msgs_state_info`` reply.

        Returns:
            One status byte per ID: unknown below the window (1), missing within it (2), above it (3), or received (4) with acknowledged (8) and no-ack-required (16) flags when known. An empty receive window returns 1 for every queried ID.
        """
        if not self._seen_msg_ids:
            return b"\x01" * len(msg_ids)
        oldest = self._seen_heap[0]
        newest = self._newest_seen_id
        return bytes(
            self._seen_msg_ids.get(msg_id, 1 if msg_id < oldest else 3 if msg_id > newest else 2) for msg_id in msg_ids
        )

    def mark_acks_sent(self, msg_ids: tuple[int, ...], *, clear_pending: bool = False) -> None:
        """Mark retained messages acknowledged only after their receipt reply was written.

        Args:
            msg_ids: IDs covered by a successfully sent acknowledgement or state reply.
            clear_pending: Remove IDs acknowledged by a state reply from the pending queue.
        """
        for msg_id in msg_ids:
            if clear_pending:
                self._pending_acks.pop(msg_id, None)
            status = self._seen_msg_ids.get(msg_id)
            if status is not None:
                self._seen_msg_ids[msg_id] = status | 8

    @property
    def pending_ack_count(self) -> int:
        """Return the number of unique message IDs awaiting acknowledgement."""
        return len(self._pending_acks)

    def oldest_pending_ack_age(self, now: float | None = None) -> float:
        """Return the age of the oldest queued acknowledgement.

        Args:
            now: Optional monotonic timestamp for deterministic measurement.

        Returns:
            Nonnegative age in seconds or ``0.0`` when the queue is empty.
        """
        if not self._pending_acks:
            return 0.0
        oldest = next(iter(self._pending_acks.values()))
        return max(0.0, (time.monotonic() if now is None else now) - oldest)

    def pop_pending_acks(self, *, limit: int | None = None) -> tuple[int, ...]:
        """Remove the oldest queued acknowledgement IDs.

        Args:
            limit: Maximum IDs to remove; ``None`` (default) removes all queued IDs.

        Returns:
            Removed IDs in acknowledgement order.
        """
        if not self._pending_acks:
            return ()
        if limit is None or limit >= len(self._pending_acks):
            batch = tuple(self._pending_acks)
            self._pending_acks.clear()
            return batch
        msg_ids: list[int] = []
        for _ in range(limit):
            msg_id, _value = self._pending_acks.popitem(last=False)
            msg_ids.append(msg_id)
        return tuple(msg_ids)

    def requeue_acks(self, msg_ids: tuple[int, ...]) -> None:
        """Restore acknowledgement IDs after an unsent batch fails.

        Args:
            msg_ids: IDs to queue unless already pending.
        """
        now = time.monotonic()
        for msg_id in msg_ids:
            if msg_id not in self._pending_acks:
                self._pending_acks[msg_id] = now
            if msg_id in self._seen_msg_ids:
                self._seen_msg_ids[msg_id] &= ~8

    def apply_server_salt(self, server_salt: int) -> None:
        """Replace the current server salt after masking it to 64 bits.

        Args:
            server_salt: New server-supplied salt.
        """
        self.server_salt = server_salt & 0xFFFFFFFFFFFFFFFF

    def correct_time_offset_from_msg_id(self, msg_id: int) -> None:
        """Refresh the server-time offset and restart client message-ID monotonicity.

        Args:
            msg_id: Server message ID supplying the authoritative timestamp.
        """
        self.observe_server_msg_id(msg_id)
        self._last_msg_id = 0
