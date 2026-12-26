"""Concurrent encrypted MTProto request sending, acknowledgement and recovery."""

from __future__ import annotations

import asyncio
import logging
import os
import secrets
import time
import zlib
from collections import OrderedDict, deque
from collections.abc import Callable
from contextlib import suppress
from dataclasses import dataclass, field, replace
from functools import partial
from typing import TYPE_CHECKING, cast

from miniproto.config import TransportConfig
from miniproto.connection.framing import QuickAckFrame
from miniproto.connection.transport import (
    ConnectionEndpoint,
    StreamConnector,
    Transport,
    TransportClosed,
    TransportError,
    open_transport,
)
from miniproto.crypto.native import mtproto_encode_message_with_ack, native_available
from miniproto.errors import AmbiguousRpcResult, PendingRpcLimitExceeded, ProtocolValidationError, TransportFlood
from miniproto.mtproto.codec import (
    _CONSTRUCTOR,
    _DESTROY_AUTH_KEY_ID,
    _DESTROY_SESSION_ID,
    _GET_FUTURE_SALTS_ID,
    _GZIP_PACKED_ID,
    _HTTP_WAIT_ID,
    _MSG_CONTAINER_ID,
    _MSG_COPY_ID,
    _MSG_RESEND_REQ_ID,
    _MSGS_ACK_ID,
    _MSGS_STATE_REQ_ID,
    _RPC_DROP_ANSWER_ID,
    _RPC_ERROR_ID,
    MAX_CONTAINER_MESSAGES,
    MAX_GZIP_WRAPPER_DEPTH,
    MAX_SERVICE_MESSAGE_IDS,
    BadMsgNotification,
    BadServerSalt,
    DecodedEncryptedMessage,
    DestroyAuthKey,
    DestroyAuthKeyResult,
    DestroySession,
    DestroySessionResult,
    FutureSalt,
    FutureSalts,
    GetFutureSalts,
    GzipPacked,
    HttpWait,
    MessageContainer,
    MessageContainerItem,
    MessageCopy,
    MsgDetailedInfo,
    MsgResendReq,
    MsgsAck,
    MsgsAllInfo,
    MsgsStateInfo,
    MsgsStateReq,
    NewSessionCreated,
    Pong,
    RpcAnswerDropped,
    RpcAnswerDroppedRunning,
    RpcAnswerUnknown,
    RpcDropAnswer,
    RpcErrorBody,
    RpcResult,
    _decode_message_body,
    _encode_container_fields,
    _encode_message_fields,
    decode_encrypted_message,
    decode_message_body,
    encode_encrypted_message,
    encode_message_body,
    encode_ping_delay_disconnect,
)
from miniproto.mtproto.state import MAX_SERVER_MSG_ID_FUTURE_SKEW, MAX_SERVER_MSG_ID_PAST_SKEW, MTProtoState
from miniproto.observability import emit_event, get_logger, get_metrics_sink, record_metric
from miniproto.raw.base import TLRequest

if TYPE_CHECKING:
    from miniproto.auth.key_exchange import AuthKeyExchangeResult
    from miniproto.connection.http import HttpTransport

DEFAULT_ACK_FLUSH_THRESHOLD = 16
DEFAULT_ACK_MAX_DELAY = 10.0
DEFAULT_ACK_FLUSH_LIMIT = MAX_SERVICE_MESSAGE_IDS
DEFAULT_PING_INTERVAL = 45.0
DEFAULT_INCOMING_QUEUE_SIZE = 256
DEFAULT_RECONNECT_COOLDOWN = 1.0
RECONNECT_FLAP_WINDOW = 10.0
_GZIP_THREAD_THRESHOLD_BYTES = 64 * 1024
_COMPRESSIBLE_METHODS = frozenset(
    {
        "channels.deleteMessages",
        "channels.getChannels",
        "channels.getMessages",
        "channels.readMessageContents",
        "messages.deleteMessages",
        "messages.editMessage",
        "messages.getChats",
        "messages.getCustomEmojiDocuments",
        "messages.getMessages",
        "messages.getQuickReplyMessages",
        "messages.getScheduledMessages",
        "messages.readMessageContents",
        "messages.sendMessage",
        "users.getUsers",
    }
)
_ENVELOPE_THREAD_THRESHOLD_BYTES = 64 * 1024
_SMALL_REPLY_LIMIT = 64 * 1024
_MAX_GZIP_WRAPPER_DEPTH = MAX_GZIP_WRAPPER_DEPTH
_MAX_INCOMING_CONTAINER_MESSAGES = MAX_CONTAINER_MESSAGES
_ACK_HISTORY_LIMIT = 4096
# Container constructor and count, two bare message headers, then the boxed ACK vector prefix
_ACK_CONTAINER_OVERHEAD = 8 + 2 * 16 + 12
_SERVICE_HISTORY_LIMIT = 64
_UNDECODED_BODY = object()
_FUTURE_SALT_COUNT = 8
_FUTURE_SALT_INITIAL_DELAY = 30.0
_FUTURE_SALT_RETRY_DELAY = 60.0
_FUTURE_SALT_RENEW_BEFORE = 300.0
_PREVIOUS_SALT_GRACE = 1800.0
_OUTGOING_SERVICE_IDS = frozenset(
    {
        _DESTROY_AUTH_KEY_ID,
        _DESTROY_SESSION_ID,
        _GET_FUTURE_SALTS_ID,
        _GZIP_PACKED_ID,
        _HTTP_WAIT_ID,
        _MSG_CONTAINER_ID,
        _MSG_COPY_ID,
        _MSG_RESEND_REQ_ID,
        _MSGS_ACK_ID,
        _MSGS_STATE_REQ_ID,
        _RPC_DROP_ANSWER_ID,
    }
)

_LOGGER = get_logger("connection.sender")
_QUICK_ACK_HISTORY_LIMIT = 1024


@dataclass(slots=True, repr=False)
class _TempKeyBinding:
    """Build a fresh binding proof for every MTProto attempt.

    Args:
        permanent_key: Permanent key used only for the inner binding proof.
        temporary_key: Temporary key and expiration established during the handshake.
        request: Most recently encoded binding method, retained to decode its result.
    """

    permanent_key: bytes
    temporary_key: AuthKeyExchangeResult
    request: object | None = None

    def build(self, session_id: int, msg_id: int) -> object:
        """Bind the proof to the exact session and ID carrying this attempt.

        Args:
            session_id: Session identifier of the sender using the temporary key.
            msg_id: Message identifier reserved under the sender write lock.
        """
        from miniproto.auth.key_exchange import build_bind_temp_auth_key

        self.request = build_bind_temp_auth_key(
            permanent_auth_key=self.permanent_key,
            temporary_auth_key=self.temporary_key,
            session_id=session_id,
            msg_id=msg_id,
        )
        return self.request


_DIRECT_QUERIES = (GetFutureSalts, DestroySession, DestroyAuthKey, MsgsStateReq, MsgResendReq)
_SERVICE_QUERIES = (*_DIRECT_QUERIES, _TempKeyBinding, RpcDropAnswer)
_ORDINARY_REPLIES = (RpcResult, Pong, MsgsAck, bytes, memoryview)


def _compressed_query(encoded: bytes) -> bytes | None:
    """Return a smaller boxed gzip query only when the wire savings justify the work.

    Args:
        encoded: Complete serialized API query including any layer and initialization wrappers.
    """
    length = len(encoded)
    if length >= 16384:
        # TDLib samples the middle of a large request before paying for the complete compression
        start = (length - 1024) // 2
        if len(zlib.compress(encoded[start : start + 1024], 1, wbits=31)) * 10 > 1024 * 9:
            return None
    payload = zlib.compress(encoded, 1, wbits=31)
    if len(payload) * 10 > length * 9:
        return None
    boxed = encode_message_body(GzipPacked(payload))
    return boxed if len(boxed) * 10 <= length * 9 else None


class _EnvelopeWorkers:
    """Bound CPU jobs shared by one client's media senders on the loop-owned executor"""

    __slots__ = ("_slots",)

    def __init__(self, limit: int) -> None:
        """Limit how many media envelopes can be processed simultaneously.

        Args:
            limit: Maximum number of active or submitted jobs across this client's media senders.
        """
        self._slots = asyncio.BoundedSemaphore(limit)

    @classmethod
    def for_client(cls, limit: int | None) -> _EnvelopeWorkers | None:
        """Select automatic parallelism only when the native codec can run concurrently.

        Args:
            limit: Explicit worker limit, zero for inline processing, or None for automatic selection.
        """
        if limit is None:
            limit = min(4, os.process_cpu_count() or 1)
            if limit < 2 or not native_available():
                return None
        return cls(limit) if limit else None

    async def run[T](self, operation: Callable[[], T]) -> T:
        """Run an envelope operation and retain the permit until the executor finishes, including after caller cancellation.

        Args:
            operation: CPU-bound function that consumes immutable packet bytes and scalar values.
        """
        await self._slots.acquire()
        try:
            future = asyncio.get_running_loop().run_in_executor(None, operation)
        except BaseException:
            self._slots.release()
            raise
        future.add_done_callback(self._finished)
        return await asyncio.shield(future)

    def _finished[T](self, future: asyncio.Future[T]) -> None:
        """Release a worker permit and observe exceptions left behind by a cancelled caller.

        Args:
            future: Completed job returned by the event loop executor.
        """
        self._slots.release()
        if not future.cancelled():
            # A cancelled caller may no longer be waiting for this result
            future.exception()


@dataclass(frozen=True, slots=True)
class QuickAckReceipt:
    """Early transport-acknowledgement metadata for one encrypted send attempt.

    A receipt confirms only that Telegram accepted the encrypted transport packet; it does not complete the RPC or replace the later result, error or MTProto service acknowledgement.

    Args:
        token: Opaque token supplied by Telegram's quick-ACK frame.
        latency_ms: Elapsed monotonic send-to-ACK time in milliseconds.
        attempt: One-based encrypted send attempt that requested the ACK.
    """

    token: int
    latency_ms: float
    attempt: int


@dataclass(slots=True)
class _SentMessage:
    """Retain a recent outgoing ID for acknowledgment, service correlation and duplicate filtering.

    Args:
        sent_at: Monotonic send time used to limit unsolicited corrections.
        seq_no: Sequence number Telegram must echo when rejecting the message.
        ack_ids: Acknowledgments to restore when Telegram rejects this message.
        rejected: Whether this attempt has already received a rejection.
        abandoned: Whether the caller stopped waiting for an answer.
        acknowledged: Whether a reply or explicit receipt confirmed this ID.
        drop_answer_for: Original query ID for a background cancellation of answer delivery.
    """

    sent_at: float
    seq_no: int | None
    ack_ids: tuple[int, ...]
    rejected: bool = False
    abandoned: bool = False
    acknowledged: bool = False
    drop_answer_for: int | None = None


@dataclass(slots=True)
class PendingRequest:
    """Internal state retained for one unresolved request and its resend aliases.

    Args:
        body: Original encoded or serializable request body.
        content_related: Whether MTProto sequence allocation marks it as content.
        future: Future completed with the RPC result or terminal exception.
        retry_safe: Whether transport loss may resend this request automatically.
        attempts: Number of encrypted send attempts already made.
        transport: Transport used for the latest attempt.
        aliases: Message IDs that currently map to this request after retries.
        initialization_ids: Request IDs carrying initialization on the current transport.
        sent_items: Message bodies and sequence numbers available for an explicit resend.
        latest_msg_id: Most recent logical request ID, excluding its optional container.
        latest_envelope_id: Most recent transport envelope containing this request.
        salt_generation: Accepted salt revision at the time of a future salt request.
        quick_ack: Whether the latest attempts request transport-level quick ACKs.
        quick_ack_callback: Optional synchronous callback for the first receipt.
        quick_ack_received: Whether a non-stale receipt was already delivered.
        quick_ack_waiter: Registered receipt correlation for the current attempt, if requested.
        expected_pong_ping_id: Ping identifier that a correlated Pong must echo,
            or ``None`` when this is not a ping request.
    """

    body: bytes | object
    content_related: bool
    future: asyncio.Future[object]
    retry_safe: bool = False
    attempts: int = 0
    transport: Transport | None = None
    aliases: set[int] = field(default_factory=set)
    quick_ack: bool = False
    quick_ack_callback: Callable[[QuickAckReceipt], None] | None = None
    quick_ack_received: bool = False
    quick_ack_waiter: QuickAckWaiter | None = None
    expected_pong_ping_id: int | None = None
    initialization_ids: set[int] | None = None
    sent_items: dict[int, MessageContainerItem] = field(default_factory=dict)
    latest_msg_id: int = 0
    latest_envelope_id: int = 0
    salt_generation: int = 0


@dataclass(slots=True, eq=False)
class QuickAckWaiter:
    """Internal correlation record linking a quick-ACK token to one attempt.

    Args:
        token: Opaque token calculated for the framed encrypted packet.
        pending: Request record to mark and notify when the token is received.
        sent_at: Monotonic timestamp captured immediately before its send.
        attempt: One-based send attempt associated with this registration.
        transport: Exact transport instance that carried the attempted packet.
    """

    token: int
    pending: PendingRequest
    sent_at: float
    attempt: int
    transport: Transport


@dataclass(frozen=True, slots=True)
class SenderState:
    """Snapshot of sender liveness and pending RPC capacity.

    Args:
        pending_count: Reserved request slots, including requests awaiting send.
        connected: Whether transport and receive-loop tasks are both live.
        receive_task_done: Whether no receive loop exists or the current one has
            finished.
    """

    pending_count: int
    connected: bool
    receive_task_done: bool


class MTProtoSender:
    """Manage a concurrent encrypted MTProto session over a reconnecting transport.

    One sender serializes message-ID/sequence assignment and transport writes
    while supporting concurrent :meth:`request` callers. It owns its receive and
    keepalive tasks after :meth:`connect`; callers must eventually
    :meth:`disconnect`. On a routine transport loss it retries only explicitly
    ``retry_safe`` requests and reports an ambiguous result for unsafe requests.
    """

    def __init__(
        self,
        endpoint: ConnectionEndpoint,
        transport_config: TransportConfig,
        state: MTProtoState,
        *,
        connector: StreamConnector | None = None,
        reconnect_attempts: int = 3,
        ping_disconnect_delay: int = 75,
        ping_interval: float = DEFAULT_PING_INTERVAL,
        ack_flush_threshold: int = DEFAULT_ACK_FLUSH_THRESHOLD,
        ack_max_delay: float = DEFAULT_ACK_MAX_DELAY,
        max_pending_rpcs: int | None = None,
        incoming_queue_size: int = DEFAULT_INCOMING_QUEUE_SIZE,
        on_salt_change: Callable[[int], None] | None = None,
        reconnect_cooldown: float = DEFAULT_RECONNECT_COOLDOWN,
    ) -> None:
        """Configure a disconnected sender and its bounded background machinery.

        Args:
            endpoint: Remote MTProto destination.
            transport_config: Transport framing, deadline and reconnect bounds.
            state: Mutable authorization/session state used to encrypt, validate,
                sequence, acknowledge and persist MTProto messages.
            connector: Optional stream factory passed to every transport open.
            reconnect_attempts: Maximum connection attempts per recovery cycle;
                defaults to 3.
            ping_disconnect_delay: Telegram disconnect timeout armed by pings;
                defaults to 75 seconds.
            ping_interval: Requested ping cadence in seconds, defaulting to 45. The sender aims for half the read deadline or 80% of the disconnect timer, whichever comes first, with a 0.05 second minimum.
            ack_flush_threshold: Pending acknowledgements that trigger an eager
                flush; clamped to at least 1 and defaults to 16.
            ack_max_delay: Maximum age before the keepalive task flushes queued
                acknowledgements; clamped to at least 0.05 s and defaults to 10.
            max_pending_rpcs: Optional hard concurrent :meth:`request` limit.
            incoming_queue_size: Bounded unsolicited-message queue capacity;
                clamped to at least 1 and defaults to 256. Oldest items are
                dropped when it is full.
            on_salt_change: Optional synchronous callback invoked after an accepted salt update. Callback exceptions increment ``sender.salt_callback_errors``.
            reconnect_cooldown: Minimum paced delay after a young connection
                dies; clamped to zero or greater and defaults to one second.

        Notes:
            Construction starts no tasks or network I/O. Methods share internal
            connect/send locks, use this instance from one event loop. HTTP and HTTPS sessions manage one separate long poll after the first API write.
        """
        self.endpoint = endpoint
        self.transport_config = transport_config
        self.state = state
        self.connection_initialized = False
        self.prepare_request: Callable[[object], object] | None = None
        self.on_new_session: Callable[[], None] | None = None
        self.on_incoming_dropped: Callable[[], None] | None = None
        self._server_session_ids: OrderedDict[int, None] = OrderedDict()
        self._binding_required = False
        self._binding_in_progress = False
        self._salt_generation = 0
        self._previous_salts: OrderedDict[int, float] = OrderedDict()
        self._future_salts: tuple[FutureSalt, ...] = ()
        self._next_salt_change = float("inf")
        self._salt_refresh_at = time.monotonic() + _FUTURE_SALT_INITIAL_DELAY
        self._salt_task: asyncio.Task[None] | None = None
        self._ping_task: asyncio.Task[None] | None = None
        self._drop_task: asyncio.Task[None] | None = None
        self._abandoned: deque[int] = deque(maxlen=_ACK_HISTORY_LIMIT)
        self._disconnect_generation = 0
        self.on_salt_change = on_salt_change
        self._connector = connector
        if reconnect_attempts < 0:
            raise ValueError("reconnect_attempts cannot be negative")
        self._reconnect_attempts = reconnect_attempts
        self._ping_disconnect_delay = ping_disconnect_delay
        # Ping before the transport read deadline so idle and flood-wait periods do not trigger avoidable reconnects
        if not 1 <= ping_disconnect_delay < 1 << 31:
            raise ValueError("ping_disconnect_delay must be a positive TL int")
        self._ping_interval = max(
            0.05, min(ping_interval, transport_config.read_timeout / 2, ping_disconnect_delay * 0.8)
        )
        self._ack_flush_threshold = max(1, ack_flush_threshold)
        self._ack_max_delay = max(0.05, ack_max_delay)
        # The encrypted packet includes a 24-byte external header, a 32-byte internal header and at least 12 bytes of padding
        self._max_body_size = ((transport_config.max_payload_size - 24) // 16) * 16 - 44
        self._ack_limit = min(DEFAULT_ACK_FLUSH_LIMIT, max(1, (self._max_body_size - 12) // 8))
        self._http_wait_task: asyncio.Task[None] | None = None
        self._http_wait_body: bytes | None = None
        self._http_session_active = False
        if transport_config.protocol in ("http", "https"):
            # Leave room for the response inside shorter read deadlines and cap the poll at Telegram's 25 second default
            max_wait = max(1, int(min(25.0, transport_config.read_timeout * 0.9) * 1000))
            self._http_wait_body = encode_message_body(HttpWait(0, 0, max_wait))
            if self._max_body_size < len(self._http_wait_body):
                raise ValueError("HTTP max_payload_size must allow an encrypted http_wait of at least 88 bytes")
        self._keepalive_tick = max(0.05, min(5.0, self._ping_interval / 4, self._ack_max_delay / 2))
        self._max_pending_rpcs = max_pending_rpcs
        self._reconnect_cooldown = max(0.0, reconnect_cooldown)
        self._last_connect_time = float("-inf")
        self._transport: Transport | None = None
        self._connect_lock = asyncio.Lock()
        self._send_lock = asyncio.Lock()
        self._envelope_workers: _EnvelopeWorkers | None = None
        self._compression_worker: _EnvelopeWorkers | None = None
        self._closing = False
        self._receive_task: asyncio.Task[None] | None = None
        self._keepalive_task: asyncio.Task[None] | None = None
        self._fatal_error: BaseException | None = None
        self._pending: dict[int, PendingRequest] = {}
        self._pending_slots_used = 0
        self._sent_message_ids: OrderedDict[int, _SentMessage] = OrderedDict()
        self._service_queries: OrderedDict[int, tuple[object, bool, int]] = OrderedDict()
        self._requested_answers: OrderedDict[int, float] = OrderedDict()
        self._quick_acks: dict[int, QuickAckWaiter | deque[QuickAckWaiter]] = {}
        self._quick_ack_count = 0
        self._quick_ack_history: OrderedDict[int, str] = OrderedDict()
        self._incoming: asyncio.Queue[DecodedEncryptedMessage] = asyncio.Queue(maxsize=max(1, incoming_queue_size))

    @property
    def is_connected(self) -> bool:
        """Return whether transport and its current receive loop are both live."""
        receive_task = self._receive_task
        return (
            self._transport is not None
            and self._transport.is_connected
            and receive_task is not None
            and not receive_task.done()
            and not self._closing
        )

    @property
    def is_usable(self) -> bool:
        """Whether this sender can serve requests, now or after self-healing.

        A sender whose transport is momentarily down (mid-reconnect or awaiting the
        reconnect cooldown after a routine server-side close) self-heals on the next
        ``request()`` via ``connect()``; tearing it down and rebuilding a fresh
        session instead would churn lanes and lose the paced-reconnect state.
        Only an explicitly disconnected sender is unusable.
        """
        return not self._closing

    @property
    def sender_state(self) -> SenderState:
        """Return a point-in-time liveness and pending-request snapshot."""
        return SenderState(
            pending_count=self._pending_slots_used,
            connected=self.is_connected,
            receive_task_done=self._receive_task.done() if self._receive_task is not None else True,
        )

    async def connect(self) -> None:
        """Open the transport and start owned receive and keepalive tasks.

        Concurrent calls serialize on a lock; a call made while already healthy
        is a no-op. A stored fatal receive-loop error is raised once and cleared
        before a new connection is attempted.

        Raises:
            BaseException: A remembered fatal receive-loop failure or any error
                raised while opening the configured transport.
        """
        if not self._connect_lock.locked() and self.is_connected:
            return
        started = time.perf_counter()
        disconnect_generation = self._disconnect_generation
        async with self._connect_lock:
            if disconnect_generation != self._disconnect_generation:
                raise TransportClosed("sender disconnected during connect")
            if self.is_connected:
                return
            fatal = self._fatal_error
            if fatal is not None:
                self._fatal_error = None
                raise fatal
            if self._closing:
                self._incoming = asyncio.Queue(maxsize=self._incoming.maxsize)
            self._closing = False
            replaced = self._transport
            previous_receive_task = self._receive_task
            self._receive_task = None
            if (
                previous_receive_task is not None
                and not previous_receive_task.done()
                and previous_receive_task is not asyncio.current_task()
            ):
                previous_receive_task.cancel()
                with suppress(asyncio.CancelledError):
                    await previous_receive_task
            await self._cancel_keepalive_task()
            await self._close_transport()
            try:
                self._transport = await open_transport(self.endpoint, self.transport_config, connector=self._connector)
            except BaseException as exc:
                if self._pending:
                    error = exc if isinstance(exc, Exception) else TransportClosed("sender connection cancelled")
                    self._fail_pending_after_transport_loss(error, failed_transport=replaced)
                raise
            if self._closing:
                await self._close_transport()
                raise TransportClosed("sender disconnected during connect")
            self.connection_initialized = False
            self._last_connect_time = time.monotonic()
            self._receive_task = asyncio.create_task(self._receive_loop())
            self._keepalive_task = asyncio.create_task(self._keepalive_loop())
            if self._http_session_active:
                self._start_http_wait(self._transport)
        if self._pending:
            await self._resend_pending()
        _emit_sender_event(
            "sender.connect", started, outcome="success", host=self.endpoint.host, port=self.endpoint.port
        )

    async def disconnect(self) -> None:
        """Stop background tasks, close the transport and fail unresolved requests.

        This is the terminal lifecycle action for this connection instance until
        a later :meth:`connect` call. Pending request futures receive
        :class:`TransportClosed`; cancellation of owned tasks is awaited.
        """
        started = time.perf_counter()
        self._closing = True
        self._http_session_active = False
        self._disconnect_generation += 1
        self._incoming.shutdown(immediate=True)
        self._fail_pending(TransportClosed("sender disconnected"))
        # A reconnecting receiver may itself hold the connect lock during a backoff or connector wait
        for task in (self._keepalive_task, self._ping_task, self._salt_task, self._drop_task, self._receive_task):
            if task is not None and task is not asyncio.current_task() and not task.done():
                task.cancel()
        async with self._connect_lock:
            await self._cancel_keepalive_task()
            receive_task = self._receive_task
            self._receive_task = None
            if receive_task is not None and receive_task is not asyncio.current_task():
                with suppress(asyncio.CancelledError):
                    await receive_task
            await self._close_transport()
            self._fail_pending(TransportClosed("sender disconnected"))
        _emit_sender_event("sender.disconnect", started, outcome="success")

    @property
    def has_fatal_error(self) -> bool:
        """Return whether the receive loop stopped on a non-transport fatal error."""
        return self._fatal_error is not None

    def take_fatal_error(self) -> BaseException | None:
        """Return and clear the most recent fatal receive-loop exception, if any."""
        fatal = self._fatal_error
        self._fatal_error = None
        return fatal

    async def bind_temp_auth_key(
        self, permanent_key: bytes, temporary_key: AuthKeyExchangeResult, request_timeout: float | None = None
    ) -> None:
        """Bind this sender's temporary authorization key and require a successful Telegram reply.

        Call this before publishing a new temporary sender to callers. A failed binding leaves ordinary requests disabled until a successful binding. The first subsequent API query initializes the connection.

        Args:
            permanent_key: Permanent key used only to protect the inner binding proof.
            temporary_key: Temporary handshake result matching this sender's encryption key.
            request_timeout: Optional timeout in seconds for the binding reply.

        Raises:
            ValueError: The temporary key belongs to a different sender.
            RuntimeError: Another request or binding is already active.
            ProtocolValidationError: Telegram did not confirm the binding.
            RpcError: Telegram rejected the temporary key or binding proof.
        """
        from miniproto.invoke import decode_rpc_response

        if temporary_key.auth_key != self.state.auth_key:
            raise ValueError("temporary key does not match the sender's authorization key")
        if self._binding_in_progress or self._pending_slots_used or self._pending:
            raise RuntimeError("bind a temporary key before issuing other requests")
        self._binding_in_progress = self._binding_required = True
        self.connection_initialized = False
        self._http_session_active = False
        try:
            if self._http_wait_task is not None:
                await self._cancel_http_wait()
            binding = _TempKeyBinding(permanent_key, temporary_key)
            raw = await self._request_service(binding, retry_safe=True, request_timeout=request_timeout)
            if (
                decode_rpc_response(raw, binding.request, max_output_size=self.transport_config.max_payload_size)
                is not True
            ):
                raise ProtocolValidationError("temp_auth_key_binding_unconfirmed")
        finally:
            try:
                if self._http_wait_task is not None:
                    await self._cancel_http_wait()
            finally:
                self._binding_in_progress = False
        self._binding_required = False

    async def request(
        self,
        body: bytes | object,
        *,
        content_related: bool = True,
        retry_safe: bool = False,
        request_timeout: float | None = None,
        quick_ack: bool = False,
        quick_ack_callback: Callable[[QuickAckReceipt], None] | None = None,
    ) -> object:
        """Send one RPC and await its decoded result with safe retry controls.

        Args:
            body: Encoded MTProto bytes or a serializable TL request object.
            content_related: Allocate a content-related sequence number, defaulting to ``True``. An API query remains content-related when compressed.
            retry_safe: Permit automatic resend with a fresh message ID after a
                transport loss; defaults to ``False`` to avoid duplicating
                unknown-side-effect RPCs.
            request_timeout: Result-wait limit in seconds, starting after the initial send completes. ``None`` waits until a result, lifecycle failure or cancellation.
            quick_ack: Request a transport quick ACK for the encrypted attempt;
                defaults to ``False`` and never completes this RPC by itself.
            quick_ack_callback: Optional synchronous callback receiving the first
                non-stale :class:`QuickAckReceipt`; supplying it also requests an
                ACK. Callback failures are isolated and recorded.

        Returns:
            The decoded ``RpcResult.result`` or a service response such as
            :class:`Pong`.

        Raises:
            PendingRpcLimitExceeded: If ``max_pending_rpcs`` capacity is full.
            ValueError: This message requires a different transport, a different sequence class or the one-way ``send`` method.
            TimeoutError: If ``request_timeout`` expires; its pending aliases
                and quick-ACK registrations are removed.
            AmbiguousRpcResult: If an unsafe request loses transport after it may
                have reached Telegram.
            TransportError: If transport recovery exhausts or Telegram rejects a message with an unrecoverable service error.
            ProtocolValidationError: If inbound framing, envelope or service-body validation fails.
            asyncio.CancelledError: If the caller cancels; its pending state is
                removed without cancelling other requests.

        Notes:
            Calls may run concurrently. Sending and message ID allocation are
            serialized internally, while futures resolve independently.
            Cancelling or timing out after a send requests that Telegram stop delivering that answer when the current connection is still available. Execution of the method itself may continue.
        """
        if quick_ack or quick_ack_callback is not None:
            if self._http_wait_body is not None:
                raise ValueError("HTTP transports do not support quick ACKs")
            if self.transport_config.mode == "tcp_full":
                raise ValueError("tcp_full does not support quick ACKs")
        body, content_related = self._prepare_outgoing(body, content_related)
        if isinstance(body, MessageContainer | MessageCopy | MsgsAck):
            raise ValueError("use send() for one-way containers, copies and acknowledgements")
        started = time.perf_counter()
        self._reserve_pending_slot()
        outcome = "success"
        error_type: str | None = None
        try:
            return await self._request_core(
                body,
                content_related=content_related,
                retry_safe=retry_safe,
                request_timeout=request_timeout,
                quick_ack=quick_ack or quick_ack_callback is not None,
                quick_ack_callback=quick_ack_callback,
                expected_pong_ping_id=_expected_pong_ping_id(body),
            )
        except asyncio.CancelledError:
            outcome = "cancelled"
            raise
        except BaseException as exc:
            outcome = "error"
            error_type = type(exc).__name__
            raise
        finally:
            self._release_pending_slot()
            if outcome == "error" or get_metrics_sink() is not None or _LOGGER.isEnabledFor(logging.DEBUG):
                _emit_sender_event(
                    "sender.request",
                    started,
                    outcome=outcome,
                    pending_count=self._pending_slots_used,
                    request_timeout=request_timeout,
                    **({"error_type": error_type} if error_type is not None else {}),
                )

    async def _request_service(
        self,
        body: bytes | object,
        *,
        content_related: bool = True,
        retry_safe: bool = False,
        request_timeout: float | None = None,
        expected_pong_ping_id: int | None = None,
    ) -> object:
        """Issue an internal service request without quick-ACK registration.

        Args:
            body: Encoded or serializable MTProto service request body.
            content_related: Whether to allocate a content-related sequence
                number; defaults to ``True``.
            retry_safe: Whether routine transport loss may resend the request;
                defaults to ``False``.
            request_timeout: Optional caller wait limit in seconds or ``None``
                to wait until completion or lifecycle failure.
            expected_pong_ping_id: Ping identifier a Pong must echo or ``None``
                when this service request does not expect a Pong.
        """
        return await self._request_core(
            body,
            content_related=content_related,
            retry_safe=retry_safe,
            request_timeout=request_timeout,
            quick_ack=False,
            quick_ack_callback=None,
            expected_pong_ping_id=expected_pong_ping_id,
        )

    async def _request_core(
        self,
        body: bytes | object,
        *,
        content_related: bool,
        retry_safe: bool,
        request_timeout: float | None,
        quick_ack: bool,
        quick_ack_callback: Callable[[QuickAckReceipt], None] | None,
        expected_pong_ping_id: int | None = None,
    ) -> object:
        """Connect, register a pending request, send it and await its future.

        Args:
            body: Encoded bytes or serializable request body retained for retry.
            content_related: Whether sequence allocation marks this as content.
            retry_safe: Whether recovery may replay the request with a new ID.
            request_timeout: Optional maximum wait in seconds for its future.
            quick_ack: Whether the encrypted attempt should request a quick ACK.
            quick_ack_callback: Callback for the first valid quick-ACK receipt,
                or ``None`` to observe no receipt callback.
            expected_pong_ping_id: Ping identifier a Pong must echo or ``None``
                when this request is not a ping.
        """
        if self._binding_required and not isinstance(body, _TempKeyBinding):
            raise RuntimeError("temporary authorization key is not bound")
        await self.connect()
        loop = asyncio.get_running_loop()
        future: asyncio.Future[object] = loop.create_future()
        pending = PendingRequest(
            body=body,
            content_related=content_related,
            future=future,
            retry_safe=retry_safe,
            quick_ack=quick_ack,
            quick_ack_callback=quick_ack_callback,
            expected_pong_ping_id=expected_pong_ping_id,
        )
        try:
            await self._send_pending(pending)
            if request_timeout is None:
                return await future
            return await asyncio.wait_for(future, timeout=request_timeout)
        except BaseException as exc:
            if isinstance(exc, asyncio.CancelledError | TimeoutError) and future.cancelled():
                self._abandon_answers(pending)
            self._remove_pending(pending)
            if not future.done():
                future.cancel()
            elif not future.cancelled():
                # A concurrent receive failure may have settled this future before the initial write returned
                future.exception()
            raise

    def _abandon_answers(self, pending: PendingRequest) -> None:
        """Stop delivery of abandoned API answers without delaying the caller.

        Args:
            pending: Cancelled or timed-out RPC with at least one transmitted attempt.
        """
        if (
            not pending.aliases
            or not self.is_connected
            or pending.transport is not self._transport
            or pending.expected_pong_ping_id is not None
            or isinstance(pending.body, _SERVICE_QUERIES)
        ):
            return
        for msg_id, item in pending.sent_items.items():
            if isinstance(item.body, MessageContainer | MessageCopy):
                continue
            sent = self._sent_message_ids.get(msg_id)
            if sent is not None and not sent.rejected and not sent.abandoned:
                sent.abandoned = True
                self._abandoned.append(msg_id)
        if self._abandoned and (self._drop_task is None or self._drop_task.done()):
            self._drop_task = asyncio.create_task(self._drop_abandoned_answers())

    async def _drop_abandoned_answers(self) -> None:
        """Coalesce cancellations into bounded service packets without starting a reconnect"""
        # A drop query is 12 bytes plus a 16-byte inner header, reserve space for the outer header and padding
        batch_limit = max(1, min(MAX_CONTAINER_MESSAGES, (self._max_body_size - 8) // 28))
        try:
            while self._abandoned:
                async with self._send_lock:
                    transport = self._transport
                    if not self._abandoned or transport is None or not self.is_connected:
                        return
                    self._activate_future_salt()
                    seq_no = self.state.next_seq_no(content_related=False)
                    items = []
                    for _ in range(min(batch_limit, len(self._abandoned))):
                        original_id = self._abandoned.popleft()
                        msg_id = self.state.next_msg_id()
                        items.append(MessageContainerItem(msg_id, seq_no, RpcDropAnswer(original_id)))
                        self._remember_sent_message_id(msg_id, seq_no=seq_no)
                        self._sent_message_ids[msg_id].drop_answer_for = original_id
                    if len(items) == 1:
                        body = items[0].body
                        outer_id = items[0].msg_id
                    else:
                        body = MessageContainer(tuple(items))
                        outer_id = self.state.next_msg_id()
                        self._remember_sent_message_id(outer_id, seq_no=seq_no)
                    payload = encode_encrypted_message(
                        self.state.auth_key,
                        self.state.server_salt,
                        self.state.session_id,
                        outer_id,
                        seq_no,
                        body,
                        client_to_server=True,
                    )
                    await transport.send(payload)
        except Exception as exc:
            record_metric("sender.drop_answer_errors", 1, attributes={"error_type": type(exc).__name__})
        finally:
            self._abandoned.clear()

    def _prepare_outgoing(self, body: object, content_related: bool) -> tuple[object, bool]:
        """Check service restrictions before reserving IDs or opening a socket.

        Args:
            body: User-supplied request object or serialized message body.
            content_related: Requested sequence-number parity before applying mandatory protocol rules.
        """
        if isinstance(body, TLRequest):
            if not content_related:
                raise ValueError("API requests must be content-related")
            return body, True
        if isinstance(body, (bytes, memoryview, bytearray)):
            constructor = int.from_bytes(body[:4], "little")
            if constructor in _OUTGOING_SERVICE_IDS:
                body = decode_message_body(bytes(body) if isinstance(body, bytearray) else body)
            elif content_related:
                return body, True
            else:
                from miniproto.raw._registry import FUNCTION_CONSTRUCTORS

                if constructor in FUNCTION_CONSTRUCTORS:
                    raise ValueError("API requests must be content-related")
        if isinstance(body, HttpWait):
            if self._http_wait_body is not None:
                raise ValueError("the sender manages http_wait automatically on HTTP transports")
            raise ValueError("http_wait requires an HTTP transport")
        if isinstance(body, DestroySession) and body.session_id & 0xFFFFFFFFFFFFFFFF == self.state.session_id:
            raise ValueError("cannot destroy the active MTProto session")
        if isinstance(body, GetFutureSalts) and not 1 <= body.num <= 64:
            raise ValueError("get_future_salts requires between 1 and 64 salts")
        if isinstance(body, GzipPacked):
            unpacked = body.unpack(max_output_size=self.transport_config.max_payload_size)
            if len(unpacked) < 4 or len(unpacked) % 4:
                raise ValueError("gzip_packed requires a complete word-aligned query")
            constructor = int.from_bytes(unpacked[:4], "little")
            if constructor in _OUTGOING_SERVICE_IDS:
                raise ValueError("gzip_packed cannot enclose a service message or another container")
            from miniproto.raw._registry import FUNCTION_CONSTRUCTORS

            # Telegram validates the enclosed API query and rejects an even sequence with error 35
            return body, constructor in FUNCTION_CONSTRUCTORS
        if isinstance(body, MsgsAck | MessageContainer | MessageCopy):
            content_related = False
        return body, content_related

    async def send(self, body: bytes | object, *, content_related: bool = True) -> int:
        """Send a one-way encrypted message and return its MTProto message ID.

        Args:
            body: Encoded bytes or serializable TL body to encrypt and send.
            content_related: Whether sequence allocation marks the message as content-related. Defaults to ``True``. Acknowledgments and containers always use an even sequence.

        Returns:
            The allocated message ID after the packet is accepted by the local
            transport write path.

        Raises:
            TransportError: If connection or send/recovery fails.
            ValueError: The message is invalid on this transport, in this session or with the requested content bit.

        Notes:
            This does not create a result future. To retry a failed write once, the sender wraps the original message in a fresh container.
        """
        body, content_related = self._prepare_outgoing(body, content_related)
        if self._binding_required:
            self._validate_binding_control(body, content_related)
        generation = self._disconnect_generation
        await self.connect()
        async with self._send_lock:
            if self._closing or generation != self._disconnect_generation:
                raise TransportClosed("sender disconnected before send")
            if self._binding_required:
                self._validate_binding_control(body, content_related)
            self._activate_future_salt()
            msg_id = self.state.next_msg_id()
            seq_no = self.state.next_seq_no(content_related=False) + int(content_related)
            if isinstance(body, MessageContainer | MessageCopy):
                self._validate_outgoing_container(body, msg_id, seq_no)
            payload = encode_encrypted_message(
                self.state.auth_key,
                self.state.server_salt,
                self.state.session_id,
                msg_id,
                seq_no,
                body,
                client_to_server=True,
            )
            if len(payload) > self.transport_config.max_payload_size:
                raise TransportError("transport payload exceeds configured maximum")
            if content_related:
                self.state.next_seq_no(content_related=True)
            ack_ids = body.msg_ids if isinstance(body, MsgsAck) else ()
            self._remember_sent_message_id(msg_id, ack_ids, seq_no=seq_no)
            if isinstance(body, MsgResendReq | MsgsStateReq | MsgsStateInfo | Pong):
                self._service_queries[msg_id] = (body, content_related, 0)
                if len(self._service_queries) > _SERVICE_HISTORY_LIMIT:
                    self._service_queries.popitem(last=False)
                if isinstance(body, MsgResendReq):
                    self._remember_requested_answers(body)
            return await self._send_payload(payload, MessageContainerItem(msg_id, seq_no, body), ack_ids)

    def _validate_binding_control(self, body: object, content_related: bool) -> None:
        """Allow only protocol replies and an exact server-requested retransmission while binding.

        Args:
            body: Normalized one-way message, including any user-supplied wrappers.
            content_related: Sequence class after enforcing the wrapper rules.
        """
        if not content_related:
            if isinstance(body, (MsgsAck, MsgResendReq, MsgsStateInfo, MsgsStateReq, Pong)):
                return
            if isinstance(body, MessageContainer) and self._binding_in_progress:
                for item in body.messages:
                    if isinstance(item.body, MsgsAck):
                        continue
                    pending = self._pending.get(item.msg_id)
                    if (
                        pending is None
                        or not isinstance(pending.body, _TempKeyBinding)
                        or pending.sent_items.get(item.msg_id) is not item
                    ):
                        break
                else:
                    return
        raise RuntimeError("temporary authorization key is not bound")

    def _validate_outgoing_container(self, body: MessageContainer | MessageCopy, msg_id: int, seq_no: int) -> None:
        """Enforce ordering, content bits and the ban on nested simple containers.

        Args:
            body: Simple container or message copy waiting to be encrypted.
            msg_id: Message identifier assigned to the wrapper.
            seq_no: Sequence number assigned after all contained messages.
        """
        messages = body.messages if isinstance(body, MessageContainer) else (body.orig_message,)
        seen: set[int] = set()
        for item in messages:
            if item.msg_id & 3 or not item.msg_id & 0xFFFFFFFF or not 0 < item.msg_id < msg_id or item.msg_id in seen:
                raise ValueError("invalid or duplicate outgoing container child ID")
            if not 0 <= item.seq_no <= seq_no:
                raise ValueError("invalid outgoing container child sequence number")
            child, content = self._prepare_outgoing(item.body, bool(item.seq_no & 1))
            if isinstance(child, MessageContainer) or (
                isinstance(body, MessageCopy) and isinstance(child, MessageCopy)
            ):
                raise ValueError("nested outgoing MTProto container")
            if isinstance(child, MessageCopy):
                self._validate_outgoing_container(child, item.msg_id, item.seq_no)
            if int(content) != item.seq_no & 1:
                raise ValueError("invalid outgoing container child content bit")
            seen.add(item.msg_id)

    async def ping(self) -> Pong:
        """Send a retry-safe ``ping_delay_disconnect`` and require its ``Pong``.

        Returns:
            Telegram's matching :class:`Pong`.

        Raises:
            TransportError: If transport handling fails or the result is not ``Pong``.
            TimeoutError: If the ping result does not arrive before ``read_timeout``.
            ProtocolValidationError: If inbound protocol validation fails.

        Notes:
            The keepalive task invokes this on its fixed cadence to prevent idle
            read deadlines and refresh Telegram's ping-disconnect timer.
        """
        ping_id = secrets.randbits(63)
        response = await self._request_service(
            encode_ping_delay_disconnect(ping_id, self._ping_disconnect_delay),
            content_related=False,
            retry_safe=True,
            request_timeout=self.transport_config.read_timeout,
            expected_pong_ping_id=ping_id,
        )
        if not isinstance(response, Pong):
            raise TransportError("ping returned a non-pong response")
        return response

    async def recv_message(self) -> DecodedEncryptedMessage:
        """Wait for the next unsolicited validated encrypted message.

        Returns:
            A message not consumed as an RPC result or MTProto service update. Application bodies have already been decompressed.

        Notes:
            The queue has the configured bounded capacity. On overflow, the
            receive loop discards the oldest unsolicited message.

        Raises:
            TransportClosed: Explicit disconnection stopped the receive queue.
        """
        try:
            return await self._incoming.get()
        except asyncio.QueueShutDown as exc:
            raise TransportClosed("sender disconnected") from exc

    def acked(self, msg_id: int) -> bool:
        """Return whether a retained explicit acknowledgment or reply confirms ``msg_id``.

        Args:
            msg_id: Outgoing MTProto message ID to look up in received ACKs.
        """
        sent = self._sent_message_ids.get(msg_id)
        return sent is not None and sent.acknowledged

    async def flush_acks(self) -> int | None:
        """Send currently queued acknowledgements or return ``None`` when empty.

        Returns:
            The outgoing acknowledgement message ID or ``None`` if there were
            no pending acknowledgements to flush.

        Raises:
            BaseException: Any send failure after restoring popped
                acknowledgements to the state queue.
        """
        msg_ids = self.state.pop_pending_acks(limit=self._ack_limit)
        if not msg_ids:
            return None
        try:
            msg_id = await self.send(MsgsAck(msg_ids=msg_ids), content_related=False)
        except BaseException:
            self.state.requeue_acks(msg_ids)
            raise
        self.state.mark_acks_sent(msg_ids)
        record_metric("sender.acks_flushed", len(msg_ids))
        return msg_id

    async def _send_pending(
        self, pending: PendingRequest, *, fail_future_on_error: bool = True, after_loss: bool = False
    ) -> int:
        """Serialize one pending attempt, including piggyback ACKs and recovery.

        Args:
            pending: Unresolved request record to encrypt, alias and send.
            fail_future_on_error: Whether terminal send/recovery errors detach
                and cancel the record's future; resends keep it false.
            after_loss: Skip a queued resend if another task already moved it to the replacement transport.
        """
        generation = self._disconnect_generation
        async with self._send_lock:
            while True:
                if pending.future.done():
                    return 0
                if self._closing or generation != self._disconnect_generation:
                    raise TransportClosed("sender disconnected before send")
                if after_loss and self._transport is not None and pending.transport is self._transport:
                    return 0
                after_loss = False
                try:
                    transport = await self._connected_transport()
                except asyncio.CancelledError:
                    self._remove_pending(pending)
                    if not pending.future.done():
                        pending.future.cancel()
                    raise
                except BaseException:
                    if fail_future_on_error:
                        self._remove_pending(pending)
                        if not pending.future.done():
                            pending.future.cancel()
                    raise
                if pending.transport is not transport:
                    pending.initialization_ids = None
                attempt = await self._encode_pending_attempt(pending, transport)
                if attempt is None:
                    if pending.future.done():
                        return 0
                    continue
                msg_id, envelope_msg_id, payload, ack_ids, token = attempt
                pending.attempts += 1
                pending.latest_msg_id = msg_id
                pending.latest_envelope_id = envelope_msg_id
                pending.salt_generation = self._salt_generation
                if isinstance(pending.body, MsgResendReq):
                    self._remember_requested_answers(pending.body)
                if not pending.future.done():
                    self._pending[msg_id] = pending
                    pending.aliases.add(msg_id)
                    if envelope_msg_id != msg_id:
                        self._pending[envelope_msg_id] = pending
                        pending.aliases.add(envelope_msg_id)
                pending.transport = transport
                self._remember_sent_message_id(msg_id, seq_no=pending.sent_items[msg_id].seq_no)
                if envelope_msg_id != msg_id:
                    self._remember_sent_message_id(
                        envelope_msg_id, ack_ids, seq_no=pending.sent_items[envelope_msg_id].seq_no
                    )
                if pending.quick_ack_waiter is not None:
                    self._discard_quick_ack_waiter(pending.quick_ack_waiter)
                if token is not None:
                    self._register_quick_ack(pending, token, transport)
                try:
                    if pending.quick_ack:
                        await transport.send(payload, quick_ack=True)
                    else:
                        await transport.send(payload)
                except asyncio.CancelledError:
                    if ack_ids:
                        self.state.requeue_acks(ack_ids)
                    self._remove_pending(pending)
                    if not pending.future.done():
                        pending.future.cancel()
                    raise
                except BaseException as exc:
                    if pending.quick_ack_waiter is not None:
                        self._discard_quick_ack_waiter(pending.quick_ack_waiter)
                    if ack_ids:
                        self.state.requeue_acks(ack_ids)
                    if pending.future.done():
                        return msg_id
                    if isinstance(exc, TransportError):
                        record_metric("sender.send_transport_errors", 1)
                    if not pending.retry_safe:
                        ambiguous = _ambiguous_rpc_result(pending, error=exc)
                        if fail_future_on_error:
                            self._remove_pending(pending)
                            if not pending.future.done():
                                pending.future.cancel()
                        raise ambiguous from exc
                    if isinstance(exc, TransportFlood) or (isinstance(exc, TransportError) and exc.code is not None):
                        raise
                    if pending.attempts > self._reconnect_attempts:
                        error = TransportError("connection retry limit exceeded")
                        if fail_future_on_error:
                            self._remove_pending(pending)
                            if not pending.future.done():
                                pending.future.cancel()
                        raise error from exc
                    try:
                        await self._reconnect(failed_transport=transport)
                    except asyncio.CancelledError:
                        self._remove_pending(pending)
                        if not pending.future.done():
                            pending.future.cancel()
                        raise
                    except BaseException:
                        if fail_future_on_error:
                            self._remove_pending(pending)
                            if not pending.future.done():
                                pending.future.cancel()
                        raise
                    continue
                if ack_ids:
                    self.state.mark_acks_sent(ack_ids)
                    record_metric("sender.acks_piggybacked", len(ack_ids))
                if self._http_wait_body is not None and self._transport is transport and not self._closing:
                    # The first POST may return only an ACK, the actual answer can arrive on the poll socket
                    if isinstance(pending.body, _TempKeyBinding):
                        self._start_http_wait(transport, binding=pending.future)
                    elif pending.expected_pong_ping_id is None and not isinstance(pending.body, _SERVICE_QUERIES):
                        self._http_session_active = True
                        self._start_http_wait(transport)
                return msg_id

    async def _encode_pending_attempt(
        self, pending: PendingRequest, transport: Transport
    ) -> tuple[int, int, bytes, tuple[int, ...], int | None] | None:
        """Encrypt one request attempt, bundling queued acknowledgements when present.

        Args:
            pending: Request whose current message ID, sequence number and body
                are encoded into this attempt.
            transport: Connection whose initialization state was used to prepare the request.

        Returns:
            The prepared attempt or ``None`` if a concurrent connection change requires re-encoding.
        """
        self._activate_future_salt()
        body = pending.body
        initializing = (
            pending.content_related
            and not self.connection_initialized
            and self.prepare_request is not None
            and pending.expected_pong_ping_id is None
            and not isinstance(body, (_SERVICE_QUERIES, GzipPacked))
        )
        if initializing and self.prepare_request is not None:
            body = self.prepare_request(body)
        # A binding proof depends on the assigned message ID, other requests can be encoded before taking any ACKs
        encoded = b"" if isinstance(body, _TempKeyBinding) else encode_message_body(body)
        if (
            256 <= len(encoded) <= self._max_body_size
            and self.transport_config.compress_requests
            and isinstance(pending.body, TLRequest)
            and type(pending.body).QUALNAME in _COMPRESSIBLE_METHODS
        ):
            if len(encoded) >= _GZIP_THREAD_THRESHOLD_BYTES:
                if self._compression_worker is None:
                    self._compression_worker = _EnvelopeWorkers(1)
                generation = self._disconnect_generation
                session_id = self.state.session_id
                packed = await self._compression_worker.run(partial(_compressed_query, encoded))
                if self._closing or generation != self._disconnect_generation:
                    raise TransportClosed("sender disconnected during request compression")
                if (
                    pending.future.done()
                    or self._transport is not transport
                    or not transport.is_connected
                    or self.state.session_id != session_id
                ):
                    return None
                self._activate_future_salt()
            else:
                packed = _compressed_query(encoded)
            if packed is not None:
                body = encoded = packed
        # Reserve the earlier child ID now, leave the ACKs queued until the serialized query size is known
        ack_msg_id = self.state.next_msg_id() if self.state.pending_ack_count else None
        msg_id = self.state.next_msg_id()
        if isinstance(body, _TempKeyBinding):
            body = body.build(self.state.session_id, msg_id)
            encoded = encode_message_body(body)
        base_seq_no = self.state.next_seq_no(content_related=False)
        seq_no = base_seq_no + int(pending.content_related)
        request_item = MessageContainerItem(msg_id, seq_no, body)
        envelope_msg_id, envelope_seq_no = msg_id, seq_no
        ack_ids: tuple[int, ...] = ()
        ack_item = None
        token = None
        try:
            workers = self._envelope_workers
            if ack_msg_id is not None:
                encoded, ack_item, ack_ids = self._encode_with_acks(request_item, ack_msg_id, base_seq_no, encoded)
                if ack_item is not None:
                    body = MessageContainer((ack_item, request_item))
                    envelope_msg_id = self.state.next_msg_id()
                    envelope_seq_no = base_seq_no + 2 * int(pending.content_related)
            if len(encoded) > self._max_body_size:
                raise TransportError("transport payload exceeds configured maximum")
            args = (
                self.state.auth_key,
                self.state.server_salt,
                self.state.session_id,
                envelope_msg_id,
                envelope_seq_no,
            )
            if workers is not None and len(encoded) >= _ENVELOPE_THREAD_THRESHOLD_BYTES:
                # Only immutable bytes and scalar values cross the thread boundary
                generation = self._disconnect_generation
                if pending.quick_ack:
                    payload, token = await workers.run(partial(mtproto_encode_message_with_ack, *args, encoded))
                else:
                    payload = await workers.run(partial(encode_encrypted_message, *args, encoded))
                if self._closing or generation != self._disconnect_generation:
                    raise TransportClosed("sender disconnected during envelope encoding")
                if (
                    pending.future.done()
                    or self._transport is not transport
                    or not transport.is_connected
                    or args[1] != self.state.server_salt
                    or args[2] != self.state.session_id
                    or self.state._last_msg_id != envelope_msg_id
                ):
                    self.state.requeue_acks(ack_ids)
                    return None
            elif pending.quick_ack:
                payload, token = mtproto_encode_message_with_ack(*args, encoded)
            else:
                payload = encode_encrypted_message(*args, encoded)
        except BaseException:
            self.state.requeue_acks(ack_ids)
            raise
        if pending.content_related:
            self.state.next_seq_no(content_related=True)
        pending.sent_items[msg_id] = request_item
        if initializing:
            if pending.initialization_ids is None:
                pending.initialization_ids = set()
            pending.initialization_ids.add(msg_id)
        if ack_item is not None:
            pending.sent_items[envelope_msg_id] = MessageContainerItem(envelope_msg_id, envelope_seq_no, body)
            self._remember_sent_message_id(ack_item.msg_id, ack_ids, seq_no=ack_item.seq_no)
        return msg_id, envelope_msg_id, payload, ack_ids, token

    def _encode_with_acks(
        self, request: MessageContainerItem, ack_msg_id: int, ack_seq_no: int, encoded: bytes
    ) -> tuple[bytes, MessageContainerItem | None, tuple[int, ...]]:
        """Serialize once and attach only the oldest ACKs that fit beside the request.

        Args:
            request: Logical RPC or HTTP wait with its allocated ID and sequence number.
            ack_msg_id: Earlier ID reserved for the optional acknowledgments.
            ack_seq_no: Non-content sequence number preceding the request.
            encoded: Already serialized request, including any gzip wrapper.
        """
        if len(encoded) < 4 or len(encoded) % 4:
            raise ValueError("MTProto container item length is invalid")
        fields = request.msg_id, request.seq_no, encoded
        capacity = (self._max_body_size - len(fields[2]) - _ACK_CONTAINER_OVERHEAD) // 8
        if capacity <= 0:
            return fields[2], None, ()
        ack_ids = self.state.pop_pending_acks(limit=min(capacity, self._ack_limit))
        if not ack_ids:
            return fields[2], None, ()
        try:
            ack = MessageContainerItem(ack_msg_id, ack_seq_no, MsgsAck(ack_ids))
            return _encode_container_fields((_encode_message_fields(ack), fields)), ack, ack_ids
        except BaseException:
            self.state.requeue_acks(ack_ids)
            raise

    async def _send_payload(self, payload: bytes, item: MessageContainerItem, ack_ids: tuple[int, ...]) -> int:
        """Send a one-way message and retry once inside a fresh container.

        Args:
            payload: Already-encrypted MTProto envelope bytes.
            item: Original ID, sequence and body to preserve on a retransmission.
            ack_ids: Any ACKs that must be restored if Telegram rejects the new container.
        """
        transport = await self._connected_transport()
        try:
            await transport.send(payload)
        except TransportError as exc:
            record_metric("sender.send_transport_errors", 1)
            if exc.code is not None:
                raise
            await self._reconnect(failed_transport=transport)
            replacement = self._transport
            if replacement is None or self._closing:
                raise
            # Telegram may already have the original ID, so never repeat it as a standalone packet
            container = (
                item.body if isinstance(item.body, MessageContainer | MessageCopy) else MessageContainer((item,))
            )
            outer_id = self.state.next_msg_id()
            outer_seq_no = self.state.next_seq_no(content_related=False)
            payload = encode_encrypted_message(
                self.state.auth_key,
                self.state.server_salt,
                self.state.session_id,
                outer_id,
                outer_seq_no,
                container,
                client_to_server=True,
            )
            self._remember_sent_message_id(outer_id, ack_ids, seq_no=outer_seq_no)
            await replacement.send(payload)
            if isinstance(item.body, MessageContainer | MessageCopy):
                return outer_id
        return item.msg_id

    async def _connected_transport(self) -> Transport:
        """Return a live transport, reconnecting when the current one is absent or closed."""
        transport = self._transport
        if transport is None or not transport.is_connected:
            await self._reconnect(failed_transport=transport)
            transport = self._transport
        if transport is None:
            raise TransportClosed("sender is not connected")
        return transport

    async def _receive_loop(self) -> None:
        """Own the receive side, resolve futures and recover routine transport loss.

        Quick-ACK frames trigger callbacks without resolving RPC futures. Transport
        errors reconnect under the connect lock and resend only retry-safe pending
        requests; malformed protocol input becomes a stored fatal error.
        """
        while not self._closing:
            if self._receive_task is not asyncio.current_task():
                # connect() installed a new receive loop during recovery, so this loop must leave the replacement stream to its owner
                return
            transport: Transport | None = None
            try:
                transport = self._transport
                if transport is None:
                    async with self._connect_lock:
                        if self._transport is None:
                            self._fail_pending(TransportClosed("sender has no transport"))
                            return
                    continue
                # Keep the last packet and its decoded views out of the idle reader frame
                await self._receive_packet(transport, await transport.recv())
            except asyncio.CancelledError:
                raise
            except (TransportError, TransportFlood) as exc:
                if self._closing or self._receive_task is not asyncio.current_task():
                    return
                if isinstance(exc, TransportFlood) or exc.code is not None:
                    self._fail_pending_after_transport_loss(exc, failed_transport=transport)
                    if self._transport is not transport:
                        continue
                    self._http_session_active = False
                    await self._close_transport()
                    return
                # Recover transport loss with paced reconnects and resend retry-safe requests, while unsafe requests report an ambiguous result
                record_metric("sender.receive_transport_errors", 1)
                try:
                    await self._reconnect(failed_transport=transport)
                except asyncio.CancelledError:
                    raise
                except Exception as exc:
                    self._fail_pending_after_transport_loss(exc, failed_transport=transport)
                    await self._close_transport()
                    return
                await self._resend_pending()
            except Exception as exc:
                if self._closing or self._receive_task is not asyncio.current_task():
                    return
                if self._transport is not transport:
                    continue
                validation_reason = exc.reason if isinstance(exc, ProtocolValidationError) else None
                if validation_reason is not None:
                    record_metric("sender.protocol_validation_errors", 1, attributes={"reason": validation_reason})
                _emit_sender_event(
                    "sender.receive_loop",
                    time.perf_counter(),
                    outcome="error",
                    error_type=type(exc).__name__,
                    pending_count=self._pending_slots_used,
                    **({"validation_reason": validation_reason} if validation_reason is not None else {}),
                )
                self._fatal_error = exc
                self._http_session_active = False
                self._fail_pending(exc)
                await self._close_transport()
                return

    async def _receive_packet(self, transport: Transport, packet: bytes | QuickAckFrame) -> None:
        """Authenticate, validate and dispatch one packet while its transport remains active.

        Args:
            transport: Connection that supplied this packet.
            packet: Framed quick acknowledgment or encrypted payload.
        """
        if self._closing or self._receive_task is not asyncio.current_task():
            return
        if self._transport is not transport:
            await self._resend_pending()
            return
        if isinstance(packet, QuickAckFrame):
            self._handle_quick_ack(packet.token)
            return
        try:
            workers = self._envelope_workers
            if workers is not None and len(packet) >= _ENVELOPE_THREAD_THRESHOLD_BYTES:
                message = await workers.run(
                    partial(decode_encrypted_message, self.state.auth_key, bytes(packet), client_to_server=False)
                )
                if (
                    self._closing
                    or self._transport is not transport
                    or self._receive_task is not asyncio.current_task()
                ):
                    return
            else:
                message = decode_encrypted_message(self.state.auth_key, packet, client_to_server=False)
            dispatch = await self._prevalidate_and_commit_incoming(message)
        except ProtocolValidationError as exc:
            if exc.reason in {"msg_id_future", "msg_id_past", "replay_floor"}:
                record_metric("sender.protocol_validation_errors", 1, attributes={"reason": exc.reason})
                return
            raise
        except ValueError as exc:
            raise _normalize_protocol_validation_error(exc) from exc
        await self._dispatch_incoming(dispatch)
        if self.state.pending_ack_count >= self._ack_flush_threshold:
            await self._flush_acks_safely()

    async def _dispatch_incoming(self, dispatch: tuple[tuple[DecodedEncryptedMessage, object], ...]) -> None:
        """Route one validated batch and group requests for missing answers.

        Args:
            dispatch: Ordered message and body pairs after transactional validation and duplicate suppression.
        """
        missing: dict[int, None] | None = None
        deferred: list[tuple[DecodedEncryptedMessage, object]] | None = None
        for candidate, body in dispatch:
            if candidate.session_id != self.state.session_id:
                return
            if isinstance(body, RpcResult):
                self._handle_rpc_result(body)
            elif isinstance(body, MsgResendReq | MsgsAllInfo | MsgsStateInfo | NewSessionCreated):
                # Do not retransmit any query that this same batch already answers
                if deferred is None:
                    deferred = []
                deferred.append((candidate, body))
            elif isinstance(body, MsgDetailedInfo):
                if self._answer_missing(body):
                    if missing is None:
                        missing = {}
                    missing[body.answer_msg_id] = None
            else:
                await self._handle_incoming(candidate, committed=True, decoded_body=body)
        if deferred:
            for candidate, body in deferred:
                if candidate.session_id != self.state.session_id:
                    return
                await self._handle_incoming(candidate, committed=True, decoded_body=body)
        if missing and dispatch[0][0].session_id == self.state.session_id:
            ids = tuple(missing)
            for start in range(0, len(ids), self._ack_limit):
                await self.send(MsgResendReq(ids[start : start + self._ack_limit]), content_related=False)

    async def _collect_incoming(
        self, message: DecodedEncryptedMessage
    ) -> list[tuple[DecodedEncryptedMessage, object, int | None]]:
        """Decode one receive tree under shared output, entry and nesting limits.

        Args:
            message: Outer encrypted message whose nested bodies share one budget.

        Returns:
            Ordered messages, decoded bodies and immediate parent container IDs.
        """
        messages: list[tuple[DecodedEncryptedMessage, object, int | None]] = []
        budget = _IncomingBudget(self.transport_config.max_payload_size)

        await self._collect_message(message, messages, budget)
        return messages

    async def _collect_message(
        self,
        candidate: DecodedEncryptedMessage,
        messages: list[tuple[DecodedEncryptedMessage, object, int | None]],
        budget: _IncomingBudget,
        parent_container_msg_id: int | None = None,
        gzip_depth: int = 0,
        container_depth: int = 0,
    ) -> None:
        """Decode a branch without retaining the receive tree in a recursive closure.

        Args:
            candidate: Outer message or nested message to decode.
            messages: Ordered batch shared by all branches.
            budget: Remaining decompression and entry allowance for the entire tree.
            parent_container_msg_id: Immediate enclosing container ID, or None for the outer message.
            gzip_depth: Gzip wrappers already traversed along this branch.
            container_depth: Containers already traversed along this branch.
        """
        body = budget.decode_body(candidate.body, container_depth=container_depth)
        while isinstance(body, GzipPacked):
            gzip_depth += 1
            if gzip_depth > _MAX_GZIP_WRAPPER_DEPTH:
                raise ProtocolValidationError("gzip_wrapper_depth", context={"maximum": _MAX_GZIP_WRAPPER_DEPTH})
            body = budget.decode_body(await budget.unpack(body), container_depth=container_depth)
        if isinstance(body, RpcResult):
            body = await _unpack_rpc_result(body, budget=budget, gzip_depth=gzip_depth)
            pending = self._pending.get(body.req_msg_id)
            if pending is None:
                sent = self._sent_message_ids.get(body.req_msg_id)
                is_drop = sent is not None and sent.drop_answer_for is not None
            else:
                is_drop = isinstance(pending.body, RpcDropAnswer)
            if is_drop:
                result = decode_message_body(_message_body_bytes(body.result))
                if isinstance(result, RpcAnswerUnknown | RpcAnswerDropped | RpcAnswerDroppedRunning):
                    body = RpcResult(body.req_msg_id, result)
                elif pending is not None and not isinstance(result, RpcErrorBody):
                    raise ProtocolValidationError("rpc_drop_answer_result")
            elif parent_container_msg_id is not None and pending is not None and isinstance(body.result, memoryview):
                result = _compact_reply(body.result)
                if result is not body.result:
                    body = RpcResult(body.req_msg_id, result)
        messages.append((candidate, body, parent_container_msg_id))
        if isinstance(body, MessageContainer | MessageCopy):
            items = body.messages if isinstance(body, MessageContainer) else (body.orig_message,)
            for item in items:
                await self._collect_message(
                    DecodedEncryptedMessage(
                        auth_key_id=candidate.auth_key_id,
                        server_salt=candidate.server_salt,
                        session_id=candidate.session_id,
                        msg_id=item.msg_id,
                        seq_no=item.seq_no,
                        body=_message_body_bytes(item.body),
                        padding=b"",
                    ),
                    messages,
                    budget,
                    candidate.msg_id,
                    gzip_depth,
                    2 if isinstance(body, MessageCopy) else 1,
                )

    async def _prevalidate_and_commit_incoming(
        self, message: DecodedEncryptedMessage
    ) -> tuple[tuple[DecodedEncryptedMessage, object], ...]:
        """Decode nested bodies, validate all IDs, then atomically commit receipt state.

        Args:
            message: Outer encrypted message whose containers and gzip wrappers are fully decoded before any incoming-state mutation commits.

        Returns:
            Decoded non-container messages ready for routing without another TL decode or gzip decompression pass.
        """
        transport = self._transport
        messages = await self._collect_incoming(message)
        if transport is not self._transport or self._closing:
            return ()
        now = self.state._wall_time()
        outer, body, _ = messages[0]
        if (
            len(messages) == 1
            and outer.server_salt == self.state.server_salt
            and not self._requested_answers
            and isinstance(body, _ORDINARY_REPLIES)
        ):
            # A single ordinary reply has no siblings to stage, clock correction or service-query fields to correlate
            content_related = bool(outer.seq_no & 1) or isinstance(body, RpcResult)
            if not self.state.validate_incoming(
                outer.msg_id, session_id=outer.session_id, now=now, allow_duplicate=True
            ):
                if content_related:
                    self.state.queue_ack(outer.msg_id)
                return ()
            self.state.commit_incoming(outer.msg_id, content_related=content_related, now=now)
            return ((outer, body),)
        seen = self.state._incoming_replay_window()
        fresh_ids: set[int] = set()
        suppressed_ids: set[int] = set()
        repeated_content_ids: list[int] = []
        provisional_time_offset = None if self.state.time_trusted else outer.msg_id / 2**32 - now
        copy_id: int | None = None
        copy_seq_no = 0
        if len(messages) > 1 and self.state.time_trusted and not self.state.has_received(outer.msg_id):
            # A correction can arrive inside a container whose own timestamp fails the old clock window
            for candidate, body, _parent in messages:
                if _corrects_clock(body) and not self.state.has_received(candidate.msg_id):
                    self._validate_bad_message_correlation(body)
                    provisional_time_offset = candidate.msg_id / 2**32 - now
                    break
        requested = self._requested_answers
        if requested:
            monotonic = time.monotonic()
            while requested and next(iter(requested.values())) <= monotonic:
                requested.popitem(last=False)
        for candidate, body, parent_container_msg_id in messages:
            if candidate.msg_id in seen:
                raise ProtocolValidationError("duplicate_msg_id_in_container", context={"msg_id": candidate.msg_id})
            fresh = self.state.validate_incoming(
                candidate.msg_id,
                session_id=candidate.session_id,
                now=now,
                provisional_time_offset=provisional_time_offset,
                provisional_seen_msg_ids=seen,
                allow_duplicate=True,
                # The wrapper supplies a fresh timestamp for an old copy or an explicitly requested answer
                check_time=not _corrects_clock(body)
                and not (
                    parent_container_msg_id is not None
                    and (parent_container_msg_id == copy_id or candidate.msg_id in requested)
                ),
            )
            if parent_container_msg_id is not None and candidate.msg_id >= parent_container_msg_id:
                raise ProtocolValidationError(
                    "container_child_msg_id_not_less",
                    context={"msg_id": candidate.msg_id, "container_msg_id": parent_container_msg_id},
                )
            if parent_container_msg_id is not None:
                parent_seq_no = copy_seq_no if parent_container_msg_id == copy_id else outer.seq_no
                if candidate.seq_no > parent_seq_no:
                    raise ProtocolValidationError("container_child_seq_no_greater")
            if isinstance(body, MessageCopy):
                copy_id, copy_seq_no = candidate.msg_id, candidate.seq_no
            if fresh and parent_container_msg_id not in suppressed_ids:
                self._validate_bad_message_correlation(body)
                if isinstance(body, MsgsStateInfo):
                    query = self._state_query(body.req_msg_id)
                    if query is not None and len(body.info) != len(query.msg_ids):
                        raise ProtocolValidationError("state_info_length")
                elif isinstance(body, FutureSalts):
                    pending = self._matched_request(body.req_msg_id)
                    if (
                        pending is not None
                        and isinstance(pending.body, GetFutureSalts)
                        and len(body.salts) > pending.body.num
                    ):
                        raise ProtocolValidationError("future_salts_count")
                fresh_ids.add(candidate.msg_id)
            else:
                suppressed_ids.add(candidate.msg_id)
                if not fresh and copy_id is not None and parent_container_msg_id == copy_id:
                    repeated_content_ids.extend((copy_id, candidate.msg_id))
                elif not fresh and (candidate.seq_no % 2 == 1 or isinstance(body, RpcResult | NewSessionCreated)):
                    repeated_content_ids.append(candidate.msg_id)
            seen.add(candidate.msg_id)
        adopt_salt = (
            outer.server_salt != self.state.server_salt
            and outer.msg_id in fresh_ids
            and self._validate_incoming_salt(outer, messages, fresh_ids)
        )
        self.state._commit_incoming_batch(
            (
                (candidate.msg_id, candidate.seq_no % 2 == 1 or isinstance(body, RpcResult | NewSessionCreated))
                for candidate, body, _parent in messages
                if candidate.msg_id in fresh_ids
            ),
            now=now,
        )
        for msg_id in repeated_content_ids:
            self.state.queue_ack(msg_id)
        if requested:
            for msg_id in fresh_ids:
                requested.pop(msg_id, None)
        if adopt_salt:
            self._replace_server_salt(outer.server_salt)
        return tuple(
            (candidate, body)
            for candidate, body, _parent in messages
            if candidate.msg_id in fresh_ids and not isinstance(body, MessageContainer | MessageCopy)
        )

    def _validate_incoming_salt(
        self,
        outer: DecodedEncryptedMessage,
        messages: list[tuple[DecodedEncryptedMessage, object, int | None]],
        fresh_ids: set[int],
    ) -> bool:
        """Check an unfamiliar salt and indicate whether a recent matching RPC confirms a rotation.

        Args:
            outer: Encrypted envelope carrying the candidate server salt.
            messages: Decoded records in this batch, including wrapper metadata.
            fresh_ids: Message identifiers accepted for the first time in this session.
        """
        salt = outer.server_salt
        if time.monotonic() < self._previous_salts.get(salt, 0.0):
            return False
        timestamp = outer.msg_id / 2**32
        if any(
            period.salt == salt and period.valid_since <= timestamp < period.valid_until + _PREVIOUS_SALT_GRACE
            for period in self._future_salts
        ):
            return False
        matching_rpc = False
        for candidate, body, _parent in messages:
            if candidate.msg_id not in fresh_ids:
                continue
            if _corrects_clock(body):
                return False
            if isinstance(body, NewSessionCreated) and body.first_msg_id in self._sent_message_ids:
                return False
            if isinstance(body, RpcResult | FutureSalts | Pong):
                msg_id = body.msg_id if isinstance(body, Pong) else body.req_msg_id
                pending = self._matched_request(msg_id)
                sent = self._sent_message_ids.get(msg_id)
                if (
                    pending is None
                    or sent is None
                    or sent.rejected
                    or time.monotonic() - sent.sent_at > MAX_SERVER_MSG_ID_PAST_SKEW
                ):
                    continue
                if isinstance(body, Pong) and pending.expected_pong_ping_id == body.ping_id:
                    return False
                if (
                    isinstance(body, FutureSalts)
                    and isinstance(pending.body, GetFutureSalts)
                    and len(body.salts) <= pending.body.num
                ):
                    return False
                if (
                    isinstance(body, RpcResult)
                    and pending.latest_msg_id == msg_id
                    and pending.salt_generation == self._salt_generation
                    and pending.expected_pong_ping_id is None
                    and not isinstance(pending.body, _DIRECT_QUERIES)
                ):
                    matching_rpc = True
        if matching_rpc:
            return True
        raise ProtocolValidationError("server_salt")

    def _validate_bad_message_correlation(self, body: object) -> None:
        """Reject bad-message service replies that do not reference a pending RPC.

        Args:
            body: Decoded service or application body being prevalidated.
        """
        if not isinstance(body, BadMsgNotification | BadServerSalt):
            return
        sent = self._sent_message_ids.get(body.bad_msg_id)
        if sent is None and body.bad_msg_id not in self._pending:
            raise ProtocolValidationError(
                "unknown_bad_msg_id", context={"bad_msg_id": body.bad_msg_id, "service": type(body).__name__}
            )
        if sent is not None:
            if time.monotonic() - sent.sent_at > MAX_SERVER_MSG_ID_PAST_SKEW:
                raise ProtocolValidationError("stale_bad_msg_id")
            if sent.seq_no is not None and sent.seq_no != body.bad_msg_seq_no:
                raise ProtocolValidationError("bad_msg_seq_no")
        if isinstance(body, BadServerSalt) and body.error_code != 48:
            raise ProtocolValidationError("bad_salt_error_code")

    async def _handle_incoming(
        self, message: DecodedEncryptedMessage, *, committed: bool = False, decoded_body: object = _UNDECODED_BODY
    ) -> None:
        """Route a validated message to RPC completion, service handling or the queue.

        Args:
            message: Decrypted inbound message, possibly a nested container leaf.
            committed: Whether incoming state was already validated and committed
                by the outer-message prevalidation pass.
            decoded_body: Body already decoded by the transactional prevalidation
                pass or the internal sentinel when this method owns decoding.
        """
        body = decoded_body
        if body is _UNDECODED_BODY or isinstance(body, MessageContainer | MessageCopy):
            messages = await self._collect_incoming(message)
            await self._dispatch_incoming(
                tuple(
                    (candidate, decoded)
                    for candidate, decoded, _parent in messages
                    if not isinstance(decoded, MessageContainer | MessageCopy)
                )
            )
            return
        if isinstance(body, tuple) and body[0] in {"ping", "ping_delay_disconnect"}:
            await self.send(Pong(message.msg_id, body[1]), content_related=False)
            return
        if isinstance(body, MsgDetailedInfo):
            if self._answer_missing(body):
                await self.send(MsgResendReq((body.answer_msg_id,)), content_related=False)
            return
        if isinstance(body, MsgsAllInfo):
            await self._process_statuses(body.msg_ids, body.info, confirmed=False)
            return
        if isinstance(body, FutureSalts):
            pending = self._matched_request(body.req_msg_id)
            if pending is not None and isinstance(pending.body, GetFutureSalts) and len(body.salts) <= pending.body.num:
                if pending.salt_generation == self._salt_generation and pending.latest_msg_id == body.req_msg_id:
                    self._store_future_salts(body)
                self._resolve_pending(pending, body.req_msg_id, body)
            return
        if isinstance(body, DestroySessionResult | DestroyAuthKeyResult):
            expected = DestroySession(body.session_id) if isinstance(body, DestroySessionResult) else DestroyAuthKey()
            for pending in self._pending_requests():
                if not pending.future.done() and pending.body == expected:
                    self._resolve_pending(pending, pending.latest_msg_id, body)
                    break
            return
        if isinstance(body, MsgsAck):
            for msg_id in body.msg_ids:
                self._acknowledge_outgoing(msg_id)
            return
        if isinstance(body, MsgsStateReq):
            await self._send_state_info(message.msg_id, body.msg_ids)
            return
        if isinstance(body, MsgsStateInfo):
            query = self._state_query(body.req_msg_id)
            if query is not None:
                if len(body.info) != len(query.msg_ids):
                    raise ProtocolValidationError("state_info_length")
                self._service_queries.pop(body.req_msg_id, None)
                if isinstance(query, MsgsStateReq):
                    await self._process_statuses(query.msg_ids, body.info, confirmed=True)
                else:
                    for msg_id in query.msg_ids:
                        self._requested_answers.pop(msg_id, None)
                pending = self._matched_request(body.req_msg_id)
                if pending is not None:
                    self._resolve_pending(pending, body.req_msg_id, body)
                else:
                    self._acknowledge_outgoing(body.req_msg_id)
            return
        if isinstance(body, MsgResendReq):
            missing = await self._resend_items(body.msg_ids)
            if missing:
                await self._send_state_info(message.msg_id, body.msg_ids)
            return
        if isinstance(body, BadServerSalt | BadMsgNotification):
            sent = self._sent_message_ids.get(body.bad_msg_id)
            if sent is not None:
                if sent.rejected:
                    return
                sent.rejected = True
                if sent.ack_ids:
                    self.state.requeue_acks(sent.ack_ids)
            pending = self._pending.get(body.bad_msg_id)
            if (
                pending is not None
                and pending.latest_msg_id
                and body.bad_msg_id not in (pending.latest_msg_id, pending.latest_envelope_id)
            ):
                # A later attempt already replaced this rejected alias
                return
            if _corrects_clock(body):
                self._next_salt_change = 0.0
                if isinstance(body, BadServerSalt):
                    self._replace_server_salt(body.new_server_salt)
                if self.state._last_msg_id > message.msg_id + (MAX_SERVER_MSG_ID_FUTURE_SKEW << 32):
                    await self._restart_sequence(body.bad_msg_id, correct_from=message.msg_id)
                else:
                    self.state.observe_server_msg_id(message.msg_id)
                    await self._retry_bad_message(body.bad_msg_id)
                return
            if body.error_code in {32, 33}:
                await self._restart_sequence(body.bad_msg_id)
                return
            self._fail_pending_for_message(
                body.bad_msg_id, TransportError(f"bad_msg_notification error_code={body.error_code}")
            )
            return
        if isinstance(body, NewSessionCreated):
            if body.unique_id in self._server_session_ids:
                return
            self._server_session_ids[body.unique_id] = None
            if len(self._server_session_ids) > 16:
                self._server_session_ids.popitem(last=False)
            self._replace_server_salt(body.server_salt)
            record_metric("sender.new_session_created", 1)
            if self.on_new_session is not None:
                try:
                    self.on_new_session()
                except Exception as exc:
                    record_metric("sender.session_callback_errors", 1, attributes={"error_type": type(exc).__name__})
            for pending in self._pending_requests():
                if pending.aliases and max(pending.aliases) < body.first_msg_id:
                    if pending.retry_safe:
                        await self._retry_bad_message(max(pending.aliases))
                    else:
                        self._fail_pending_request(pending, _ambiguous_rpc_result(pending))
            return
        if isinstance(body, Pong):
            pending = self._matched_request(body.msg_id)
            if pending is not None and pending.expected_pong_ping_id == body.ping_id:
                self._resolve_pending(pending, body.msg_id, body)
            return
        if isinstance(body, RpcResult):
            self._handle_rpc_result(body)
            return
        if isinstance(body, memoryview):
            body = _compact_reply(body)
        if isinstance(body, bytes | memoryview) and body is not message.body:
            # Keep the bounded decompression result for the update consumer
            message = replace(message, body=body)
        self._put_incoming(message)

    def _handle_rpc_result(self, body: RpcResult) -> None:
        """Resolve the matching API call or drop-answer request while ignoring other service queries.

        Args:
            body: Validated RPC result, with any response compression already removed.
        """
        pending = self._matched_request(body.req_msg_id)
        result = body.result
        if pending is None:
            sent = self._sent_message_ids.get(body.req_msg_id)
            if sent is not None and sent.drop_answer_for is not None:
                self._acknowledge_outgoing(body.req_msg_id)
                if isinstance(result, RpcAnswerDropped | RpcAnswerDroppedRunning):
                    self._acknowledge_outgoing(sent.drop_answer_for)
            return
        is_error = isinstance(result, (bytes, memoryview)) and _CONSTRUCTOR.unpack_from(result)[0] == _RPC_ERROR_ID
        if not is_error:
            if pending.expected_pong_ping_id is not None or isinstance(pending.body, _DIRECT_QUERIES):
                # Direct service results have their own correlation fields
                return
            if (
                pending.initialization_ids
                and body.req_msg_id in pending.initialization_ids
                and pending.transport is self._transport
            ):
                self.connection_initialized = True
            if isinstance(pending.body, RpcDropAnswer) and isinstance(
                result, RpcAnswerDropped | RpcAnswerDroppedRunning
            ):
                self._acknowledge_outgoing(pending.body.req_msg_id)
                original = self._matched_request(pending.body.req_msg_id)
                if original is not None and original is not pending:
                    self._remove_pending(original)
                    original.future.cancel()
        self._resolve_pending(pending, body.req_msg_id, result)

    def _matched_request(self, msg_id: int) -> PendingRequest | None:
        """Correlate a reply with a logical request, excluding its container aliases.

        Args:
            msg_id: Outgoing request identifier referenced by the reply.
        """
        pending = self._pending.get(msg_id)
        if pending is None or pending.future.done():
            return None
        if msg_id != pending.latest_msg_id:
            sent = self._sent_message_ids.get(msg_id)
            if sent is not None and sent.rejected:
                return None
        item = pending.sent_items.get(msg_id)
        if item is not None and isinstance(item.body, MessageContainer | MessageCopy):
            return None
        return pending

    def _acknowledge_outgoing(self, msg_id: int) -> None:
        """Record an explicit receipt or reply for a retained outgoing ID.

        Args:
            msg_id: Client message confirmed by the server.
        """
        sent = self._sent_message_ids.get(msg_id)
        if sent is not None:
            sent.acknowledged = True

    def _resolve_pending(self, pending: PendingRequest, msg_id: int, result: object) -> None:
        """Acknowledge the original request, remove its aliases and deliver the result.

        Args:
            pending: Unresolved logical request matched by the reply.
            msg_id: Specific request ID confirmed by Telegram.
            result: Result bytes or decoded service reply to deliver to the caller.
        """
        self._acknowledge_outgoing(msg_id)
        self._remove_pending(pending, matched_msg_id=msg_id)
        pending.future.set_result(result)

    def _answer_missing(self, body: MsgDetailedInfo) -> bool:
        """Acknowledge a retained answer again or indicate that it needs retransmission.

        Args:
            body: Detailed server notice identifying an answer or unsolicited message.
        """
        if body.answer_msg_id <= 0 or not body.answer_msg_id & 1:
            return False
        if body.msg_id is not None:
            if body.msg_id not in self._pending and body.msg_id not in self._sent_message_ids:
                return False
            self._acknowledge_outgoing(body.msg_id)
            sent = self._sent_message_ids.get(body.msg_id)
            if sent is not None and sent.abandoned:
                self.state.queue_ack(body.answer_msg_id)
                return False
        if self.state.has_received(body.answer_msg_id):
            self.state.queue_ack(body.answer_msg_id)
            return False
        return True

    def _state_query(self, msg_id: int) -> MsgsStateReq | MsgResendReq | None:
        """Find the exact service query behind an ordered status response.

        Args:
            msg_id: Client request identifier echoed by a state reply.
        """
        pending = self._matched_request(msg_id)
        if pending is not None:
            query = pending.body
        else:
            service = self._service_queries.get(msg_id)
            if service is None:
                return None
            query = service[0]
        return query if isinstance(query, MsgsStateReq | MsgResendReq) else None

    def _remember_requested_answers(self, query: MsgResendReq) -> None:
        """Allow a recently requested old answer to use the timestamp of a fresh enclosing container.

        Args:
            query: Explicit request for the server to retransmit specific message IDs.
        """
        deadline = time.monotonic() + MAX_SERVER_MSG_ID_PAST_SKEW
        for msg_id in query.msg_ids:
            if msg_id > 0 and msg_id & 1:
                self._requested_answers[msg_id] = deadline
                self._requested_answers.move_to_end(msg_id)
                if len(self._requested_answers) > MAX_SERVICE_MESSAGE_IDS:
                    self._requested_answers.popitem(last=False)

    async def _process_statuses(self, msg_ids: tuple[int, ...], info: bytes, *, confirmed: bool) -> None:
        """Apply ordered status bytes without replaying unknown, acknowledged or superseded attempts.

        Args:
            msg_ids: Message IDs named by the query or unsolicited status notice.
            info: Exactly one status byte for every named message.
            confirmed: Whether a matching explicit state query established that missing messages require new IDs.
        """
        missing = []
        for msg_id, status in zip(msg_ids, info, strict=True):
            if status & 7 == 4:
                self._acknowledge_outgoing(msg_id)
            elif status & 7 in (2, 3):
                missing.append(msg_id)
        if not missing:
            return
        if not confirmed:
            await self._resend_items(tuple(msg_id for msg_id in missing if not self.acked(msg_id)))
            return
        for msg_id in dict.fromkeys(missing):
            pending = self._matched_request(msg_id)
            if pending is not None and msg_id == pending.latest_msg_id and not self.acked(msg_id):
                await self._retry_request(pending)

    async def _resend_items(self, msg_ids: tuple[int, ...]) -> bool:
        """Resend known messages with their original IDs inside fresh containers and report whether any were missing.

        Args:
            msg_ids: Client message IDs requested for retransmission, in server order.
        """
        missing = False
        resent: set[int] = set()
        for msg_id in dict.fromkeys(msg_ids):
            pending = self._pending.get(msg_id)
            if msg_id & 1 or pending is None or pending.future.done() or msg_id not in pending.sent_items:
                missing = True
                continue
            item = pending.sent_items[msg_id]
            container = item.body if isinstance(item.body, MessageContainer) else MessageContainer((item,))
            if any(child.msg_id in resent for child in container.messages):
                continue
            if pending.attempts > self._reconnect_attempts:
                self._fail_pending_request(pending, TransportError("message retry limit exceeded"))
                continue
            pending.attempts += 1
            try:
                outer_id = await self.send(container, content_related=False)
            except TransportError as exc:
                self._fail_pending_request(
                    pending, exc if pending.retry_safe else _ambiguous_rpc_result(pending, error=exc)
                )
            else:
                resent.update(child.msg_id for child in container.messages)
                if not pending.future.done():
                    pending.aliases.add(outer_id)
                    pending.latest_envelope_id = outer_id
                    pending.sent_items[outer_id] = MessageContainerItem(
                        outer_id, self.state.next_seq_no(content_related=False), container
                    )
                    self._pending[outer_id] = pending
        return missing

    async def _send_state_info(self, req_msg_id: int, msg_ids: tuple[int, ...]) -> None:
        """Answer a state query or an unfulfillable resend query using retained receipt state.

        Args:
            req_msg_id: Server message carrying the state or resend query.
            msg_ids: Queried IDs whose status bytes must retain the same order.
        """
        info = self.state.message_statuses(msg_ids)
        acknowledged = tuple(msg_id for msg_id, status in zip(msg_ids, info, strict=True) if status & 4)
        sent_id = await self.send(MsgsStateInfo(req_msg_id=req_msg_id, info=info), content_related=False)
        receipts = (*acknowledged, req_msg_id)
        sent = self._sent_message_ids.get(sent_id)
        if sent is not None:
            sent.ack_ids = receipts
        self.state.mark_acks_sent(receipts, clear_pending=True)

    def _put_incoming(self, message: DecodedEncryptedMessage) -> None:
        """Queue an unsolicited message, evicting the oldest item on overflow.

        Args:
            message: Validated application message not consumed by RPC/service
                handling.
        """
        queue = self._incoming
        while True:
            try:
                queue.put_nowait(message)
                return
            except asyncio.QueueFull:
                try:
                    queue.get_nowait()
                except asyncio.QueueEmpty:
                    continue
                record_metric("sender.incoming_dropped", 1)
                if self.on_incoming_dropped is not None:
                    try:
                        self.on_incoming_dropped()
                    except Exception as exc:
                        record_metric(
                            "sender.incoming_callback_errors", 1, attributes={"error_type": type(exc).__name__}
                        )

    def _notify_salt_change(self) -> None:
        """Invoke the optional salt-persistence callback without exposing its errors."""
        callback = self.on_salt_change
        if callback is None:
            return
        try:
            callback(self.state.server_salt)
        except Exception as exc:
            record_metric("sender.salt_callback_errors", 1, attributes={"error_type": type(exc).__name__})

    def _replace_server_salt(self, salt: int) -> None:
        """Invalidate older scheduled salts after a server correction.

        Args:
            salt: New active salt supplied by an authenticated server message.
        """
        self._salt_generation += 1
        self._future_salts = ()
        self._next_salt_change = float("inf")
        self._salt_refresh_at = time.monotonic() + _FUTURE_SALT_INITIAL_DELAY
        self._set_active_salt(salt)

    def _set_active_salt(self, salt: int) -> None:
        """Switch salts and retain a bounded window for messages using the previous salt.

        Args:
            salt: Validated server salt to use on subsequent sends.
        """
        previous = self.state.server_salt
        if previous == salt:
            return
        if previous:
            self._previous_salts[previous] = time.monotonic() + _PREVIOUS_SALT_GRACE
            self._previous_salts.move_to_end(previous)
            if len(self._previous_salts) > _FUTURE_SALT_COUNT:
                self._previous_salts.popitem(last=False)
        self.state.apply_server_salt(salt)
        self._notify_salt_change()

    def _store_future_salts(self, response: FutureSalts) -> None:
        """Order valid salt periods and schedule renewal before continuous coverage ends.

        Args:
            response: Server reply matched to the specific request and its maximum count.
        """
        now = self.state._wall_time() + self.state.time_offset
        if not now - MAX_SERVER_MSG_ID_PAST_SKEW <= response.now <= now + MAX_SERVER_MSG_ID_FUTURE_SKEW:
            return
        periods = tuple(
            sorted(
                (
                    period
                    for period in response.salts
                    if period.valid_since < period.valid_until and period.valid_until > now
                ),
                key=lambda period: (period.valid_since, period.valid_until),
            )
        )
        if not periods:
            return
        covered_until = now
        for period in periods:
            if period.valid_since > covered_until:
                break
            covered_until = max(covered_until, period.valid_until)
        self._salt_generation += 1
        self._future_salts = periods
        self._salt_refresh_at = time.monotonic() + max(
            _FUTURE_SALT_RETRY_DELAY, covered_until - now - _FUTURE_SALT_RENEW_BEFORE
        )
        self._next_salt_change = 0.0
        self._activate_future_salt()

    def _activate_future_salt(self) -> None:
        """Use only a currently valid salt, preferring the latest start during overlaps"""
        if not self._future_salts:
            return
        now = self.state._wall_time() + self.state.time_offset
        if now < self._next_salt_change:
            return
        next_change = float("inf")
        active = None
        for period in self._future_salts:
            if period.valid_since > now:
                next_change = min(next_change, period.valid_since)
                break
            if period.valid_until > now:
                active = period.salt
                next_change = period.valid_until
        self._next_salt_change = next_change
        if active is not None and active != self.state.server_salt:
            self._set_active_salt(active)

    async def _refresh_future_salts(self) -> None:
        """Fetch salts outside the keepalive loop so a slow answer cannot postpone pings or ACKs"""
        try:
            await self._request_service(
                GetFutureSalts(_FUTURE_SALT_COUNT),
                content_related=False,
                retry_safe=True,
                request_timeout=self.transport_config.read_timeout,
            )
        except Exception as exc:
            record_metric("sender.salt_refresh_errors", 1, attributes={"error_type": type(exc).__name__})

    def _start_http_wait(self, transport: Transport, *, binding: asyncio.Future[object] | None = None) -> None:
        """Arm one HTTP poll after a query write or restore the active session after a reconnect.

        Args:
            transport: Current HTTP transport owning a dedicated poll socket.
            binding: Only the binding answer may be awaited until the temporary key is confirmed.
        """
        body = self._http_wait_body
        if body is None or self._http_wait_task is not None or (binding is not None and binding.done()):
            return
        self._http_wait_task = asyncio.create_task(
            self._http_wait_loop(cast("HttpTransport", transport), body, binding)
        )

    async def _cancel_http_wait(self) -> None:
        """Abort and join the dedicated poll before replacing its connection, key or session."""
        task = self._http_wait_task
        self._http_wait_task = None
        if task is not None and task is not asyncio.current_task():
            task.cancel()
            await asyncio.gather(task, return_exceptions=True)

    async def _http_wait_loop(
        self, transport: HttpTransport, body: bytes, binding: asyncio.Future[object] | None
    ) -> None:
        """Send HTTP-only non-content waits and let the normal receiver own all responses and recovery.

        Args:
            transport: HTTP connection owning both regular requests and the poll socket.
            body: Pre-serialized wait with a deadline inside this transport's read timeout.
            binding: Optional temporary-key binding future that limits this poll's lifetime.
        """
        while True:
            ack_ids: tuple[int, ...] = ()
            receipts: tuple[_SentMessage, ...] = ()
            session_id = self.state.session_id
            try:
                async with self._send_lock:
                    if (
                        self._transport is not transport
                        or not self.is_connected
                        or self._http_wait_task is not asyncio.current_task()
                    ):
                        return
                    if binding is None:
                        if self._binding_required or not self._http_session_active:
                            return
                    elif binding.done() or not self._binding_in_progress:
                        return
                    self._activate_future_salt()
                    session_id = self.state.session_id
                    seq_no = self.state.next_seq_no(content_related=False)
                    ack_msg_id = self.state.next_msg_id() if self.state.pending_ack_count else None
                    wait_id = self.state.next_msg_id()
                    encoded = body
                    if ack_msg_id is not None:
                        wait_item = MessageContainerItem(wait_id, seq_no, body)
                        encoded, _ack, ack_ids = self._encode_with_acks(wait_item, ack_msg_id, seq_no, encoded)
                    envelope_id = self.state.next_msg_id() if ack_ids else wait_id
                    payload = encode_encrypted_message(
                        self.state.auth_key, self.state.server_salt, session_id, envelope_id, seq_no, encoded
                    )
                    self._remember_sent_message_id(wait_id, seq_no=seq_no)
                    if ack_ids and ack_msg_id is not None:
                        self._remember_sent_message_id(ack_msg_id, ack_ids, seq_no=seq_no)
                        self._remember_sent_message_id(envelope_id, ack_ids, seq_no=seq_no)
                        receipts = (self._sent_message_ids[ack_msg_id], self._sent_message_ids[envelope_id])
                # Only ID assignment and encryption need the write lock, ordinary RPCs can run throughout the wait
                await transport.send_http_wait(payload)
            except BaseException as exc:
                if ack_ids and self.state.session_id == session_id:
                    self.state.requeue_acks(ack_ids)
                if not isinstance(exc, Exception):
                    raise
                # Transport failures are also queued on recv(), which owns reconnects and fatal error propagation
                record_metric("sender.http_wait_errors", 1, attributes={"error_type": type(exc).__name__})
                if not isinstance(exc, (TransportError, TransportFlood)) and self._transport is transport:
                    # A local encode failure has no HTTP response to wake the receiver or settle outstanding queries
                    self._fatal_error = exc
                    self._http_session_active = False
                    self._fail_pending(exc)
                    if self._receive_task is not None:
                        self._receive_task.cancel()
                    await self._close_transport()
                return
            # recv() can process a rejection before the HTTP task returns from publishing its response
            if ack_ids and self.state.session_id == session_id and not any(sent.rejected for sent in receipts):
                self.state.mark_acks_sent(ack_ids)
                record_metric("sender.acks_piggybacked", len(ack_ids))
            # Give the receiver a turn to process salt corrections and queue receipts before the next POST
            await asyncio.sleep(0)

    async def _keepalive_ping(self) -> None:
        """Limit each background ping to its own send interval"""
        try:
            async with asyncio.timeout(self._ping_interval):
                await self.ping()
        except Exception as exc:
            record_metric("sender.keepalive_errors", 1, attributes={"error_type": type(exc).__name__})

    async def _flush_acks_safely(self) -> None:
        """Flush acknowledgements from the receive loop while isolating non-cancel errors."""
        try:
            await self.flush_acks()
        except asyncio.CancelledError:
            raise
        except Exception as exc:
            record_metric("sender.ack_flush_errors", 1, attributes={"error_type": type(exc).__name__})

    async def _keepalive_loop(self) -> None:
        """Periodically flush old ACKs and ping while this connection owns the task."""
        # Only another ping_delay_disconnect resets Telegram's disconnect timer, so keepalive pings continue during ordinary RPC traffic
        last_ping = time.monotonic()
        while not self._closing:
            await asyncio.sleep(self._keepalive_tick)
            if self._closing or self._keepalive_task is not asyncio.current_task():
                return
            receive_task = self._receive_task
            if receive_task is None or receive_task.done():
                return
            if self._binding_required or not self.is_connected:
                continue
            try:
                self._activate_future_salt()
                now = time.monotonic()
                if (
                    self.state.time_trusted
                    and now >= self._salt_refresh_at
                    and (self._salt_task is None or self._salt_task.done())
                ):
                    self._salt_refresh_at = now + _FUTURE_SALT_RETRY_DELAY
                    self._salt_task = asyncio.create_task(self._refresh_future_salts())
                if (
                    self._http_wait_body is None
                    and now - last_ping >= self._ping_interval
                    and (self._ping_task is None or self._ping_task.done())
                ):
                    record_metric("sender.keepalive_pings", 1)
                    self._ping_task = asyncio.create_task(self._keepalive_ping())
                    last_ping = now
                if self.state.pending_ack_count > 0 and self.state.oldest_pending_ack_age() >= self._ack_max_delay:
                    await self.flush_acks()
            except asyncio.CancelledError:
                raise
            except Exception as exc:
                record_metric("sender.keepalive_errors", 1, attributes={"error_type": type(exc).__name__})

    async def _cancel_keepalive_task(self) -> None:
        """Stop the timer and both bounded service calls without cancelling the current task"""
        tasks = (self._keepalive_task, self._ping_task, self._salt_task, self._drop_task)
        self._keepalive_task = self._ping_task = self._salt_task = self._drop_task = None
        self._abandoned.clear()
        for task in tasks:
            if task is None or task.done() or task is asyncio.current_task():
                continue
            task.cancel()
            with suppress(asyncio.CancelledError):
                await task

    def _remember_sent_message_id(
        self, msg_id: int, ack_ids: tuple[int, ...] = (), *, seq_no: int | None = None
    ) -> None:
        """Retain one locally written message ID in a bounded acknowledgement filter.

        Args:
            msg_id: Locally allocated outgoing message identifier.
            ack_ids: Server messages acknowledged by this outgoing message or container.
            seq_no: Sequence number echoed by a valid rejection notification.
        """
        self._sent_message_ids[msg_id] = _SentMessage(time.monotonic(), seq_no, ack_ids)
        self._sent_message_ids.move_to_end(msg_id)
        while len(self._sent_message_ids) > _ACK_HISTORY_LIMIT:
            expired, _value = self._sent_message_ids.popitem(last=False)
            self._service_queries.pop(expired, None)

    async def _resend_pending(self) -> None:
        """Re-send in-flight requests that were sent on a now-dead transport.

        Retry-safe requests keep their original future and get a fresh msg_id, so
        those callers do not observe a routine server-side connection close. Unsafe
        requests surface an ambiguous result instead of being replayed.
        """
        current = self._transport
        stale = [pending for pending in self._pending_requests() if pending.transport is not current]
        for pending in stale:
            if pending.transport is self._transport:
                continue
            if pending.future.done():
                self._remove_pending(pending)
                continue
            if not pending.retry_safe:
                self._fail_pending_request(pending, _ambiguous_rpc_result(pending))
                continue
            if pending.attempts > self._reconnect_attempts:
                # "connection" keeps this classified as transient by the media layer
                self._fail_pending_request(pending, TransportError("connection retry limit exceeded"))
                continue
            try:
                if await self._send_pending(pending, fail_future_on_error=False, after_loss=True):
                    record_metric("sender.pending_resends", 1)
            except asyncio.CancelledError:
                raise
            except Exception as exc:
                if not pending.future.done():
                    self._fail_pending_request(pending, exc)

    async def _restart_sequence(self, rejected_id: int, *, correct_from: int | None = None) -> None:
        """Start a new session after Telegram rejects the sequence and reissue only eligible pending calls.

        Args:
            rejected_id: Rejected local request or container message identifier.
            correct_from: Server message ID for a clock rollback that requires a new sequence.
        """
        rejected = self._pending.get(rejected_id)
        async with self._send_lock:
            self._http_session_active = False
            if self._http_wait_task is not None:
                await self._cancel_http_wait()
            pending_requests = self._pending_requests()
            if correct_from is not None:
                self.state.correct_time_offset_from_msg_id(correct_from)
            self.state.reset_session()
            self._abandoned.clear()
            self._server_session_ids.clear()
            self._service_queries.clear()
            self._requested_answers.clear()
            self.connection_initialized = False
            self._sent_message_ids.clear()
            for pending in pending_requests:
                self._remove_pending(pending)
                pending.initialization_ids = None
                pending.sent_items.clear()
        try:
            for pending in pending_requests:
                if pending.future.done():
                    continue
                if isinstance(pending.body, MsgsStateReq | MsgResendReq | RpcDropAnswer):
                    self._fail_pending_request(pending, TransportClosed("underlying MTProto session changed"))
                elif pending is not rejected and not pending.retry_safe:
                    self._fail_pending_request(pending, _ambiguous_rpc_result(pending))
                else:
                    await self._retry_request(pending)
        except BaseException:
            # Requests waiting for reissue have no registered aliases until they are sent
            for pending in pending_requests:
                if not pending.future.done() and not pending.aliases:
                    self._fail_pending_request(pending, TransportClosed("session restart interrupted"))
            raise

    async def _retry_bad_message(self, bad_msg_id: int) -> None:
        """Retry a pending request referenced by Telegram's resend/bad-message signal.

        Args:
            bad_msg_id: Current pending alias named by the service signal.
        """
        pending = self._pending.get(bad_msg_id)
        if pending is not None:
            if not pending.future.done():
                await self._retry_request(pending)
            return
        service = self._service_queries.pop(bad_msg_id, None)
        if service is None:
            return
        body, content_related, retries = service
        if retries >= self._reconnect_attempts:
            record_metric("sender.service_retry_exhausted", 1)
            return
        prior = self._sent_message_ids.get(bad_msg_id)
        new_id = await self.send(body, content_related=content_related)
        self._service_queries[new_id] = (body, content_related, retries + 1)
        if prior is not None and prior.ack_ids:
            self._sent_message_ids[new_id].ack_ids = prior.ack_ids
            self.state.mark_acks_sent(prior.ack_ids, clear_pending=True)

    async def _retry_request(self, pending: PendingRequest) -> None:
        """Send one protocol-authorized retry, delivering any failure to this request.

        Args:
            pending: Pending caller whose request Telegram explicitly rejected.
        """
        if pending.attempts > self._reconnect_attempts:
            self._fail_pending_request(pending, TransportError("message retry limit exceeded"))
            return
        record_metric("sender.bad_message_retries", 1)
        try:
            await self._send_pending(pending, fail_future_on_error=False)
        except Exception as exc:
            self._fail_pending_request(pending, exc)

    def _fail_pending_for_message(self, msg_id: int, exc: Exception) -> None:
        """Fail the unresolved request whose current alias is ``msg_id``.

        Args:
            msg_id: Message-ID alias used to locate the pending request.
            exc: Terminal exception to place on its unresolved future.
        """
        pending = self._pending.get(msg_id)
        if pending is not None and not pending.future.done():
            self._fail_pending_request(pending, exc)

    def _fail_pending(self, exc: Exception) -> None:
        """Fail and detach every distinct pending request with one exception.

        Args:
            exc: Terminal exception shared by every unresolved request.
        """
        for pending in self._pending_requests():
            self._fail_pending_request(pending, exc)
        self._pending.clear()

    def _fail_pending_after_transport_loss(self, exc: Exception, *, failed_transport: Transport | None) -> None:
        """Fail only requests tied to a failed transport, preserving safe semantics.

        Args:
            exc: Recovery failure to expose to retry-safe requests.
            failed_transport: Transport instance whose requests are eligible for
                failure; ``None`` matches pending records without a transport.
        """
        for pending in self._pending_requests():
            if pending.transport is not failed_transport:
                continue
            terminal = exc if pending.retry_safe else _ambiguous_rpc_result(pending, error=exc)
            if terminal is not exc:
                terminal.__cause__ = exc
            self._fail_pending_request(pending, terminal)

    def _pending_requests(self) -> tuple[PendingRequest, ...]:
        """Return unique pending records despite multiple message-ID aliases."""
        return tuple({id(pending): pending for pending in self._pending.values()}.values())

    def _pending_alias_count(self) -> int:
        """Return the number of message-ID aliases currently registered."""
        return len(self._pending)

    def _reserve_pending_slot(self) -> None:
        """Reserve request capacity and atomically publish its pending-RPC metric."""
        used = self._pending_slots_used
        configured = self._max_pending_rpcs
        if configured is not None and used >= configured:
            record_metric("sender.pending_rpc_limit_exceeded", 1, attributes={"used": used, "configured": configured})
            raise PendingRpcLimitExceeded(f"sender already has {used} pending RPCs (max_pending_rpcs={configured})")
        self._pending_slots_used = used + 1
        try:
            record_metric("sender.pending_rpcs", self._pending_slots_used, unit="count")
        except BaseException:
            self._pending_slots_used = used
            raise

    def _release_pending_slot(self) -> None:
        """Release one request capacity reservation and publish the new metric."""
        used = self._pending_slots_used
        assert used > 0, "pending RPC slot counter underflow"
        self._pending_slots_used = used - 1
        record_metric("sender.pending_rpcs", self._pending_slots_used, unit="count")

    def _remove_pending(self, pending: PendingRequest, *, matched_msg_id: int | None = None) -> None:
        """Detach all aliases and quick-ACK correlations for a pending request.

        Args:
            pending: Request record whose aliases and ACK waiters are removed.
            matched_msg_id: Optional just-matched alias to pop directly before
                scanning the record's remaining aliases.
        """
        if pending.quick_ack_waiter is not None:
            self._discard_quick_ack_waiter(pending.quick_ack_waiter)
        if matched_msg_id is not None:
            self._pending.pop(matched_msg_id, None)
        for msg_id in pending.aliases:
            if self._pending.get(msg_id) is pending:
                self._pending.pop(msg_id, None)
        pending.aliases.clear()

    def _fail_pending_request(self, pending: PendingRequest, exc: Exception) -> None:
        """Detach one pending request and complete its future exceptionally once.

        Args:
            pending: Unresolved request record to remove and fail.
            exc: Exception to set unless the future already completed.
        """
        self._remove_pending(pending)
        if not pending.future.done():
            pending.future.set_exception(exc)

    async def _close_transport(self) -> None:
        """Discard the current transport, remove its ACK waiters and close it."""
        transport = self._transport
        self._transport = None
        self.connection_initialized = False
        if self._http_wait_task is not None:
            await self._cancel_http_wait()
        if transport is not None:
            self._remove_quick_acks_for_transport(transport)
            await transport.close()

    def _register_quick_ack(self, pending: PendingRequest, token: int, transport: Transport) -> None:
        """Register a per-attempt quick-ACK token before writing its packet.

        Args:
            pending: Request whose callback and receipt state this token tracks.
            token: Receipt derived alongside the message key.
            transport: Exact connection that will transmit this attempt.
        """
        waiter = QuickAckWaiter(
            token=token, pending=pending, sent_at=time.perf_counter(), attempt=pending.attempts, transport=transport
        )
        # A token normally has one owner, only collisions need a FIFO
        current = self._quick_acks.get(token)
        if current is None:
            self._quick_acks[token] = waiter
        elif isinstance(current, QuickAckWaiter):
            self._quick_acks[token] = deque((current, waiter))
        else:
            current.append(waiter)
        pending.quick_ack_waiter = waiter
        self._quick_ack_count += 1
        record_metric("sender.quick_ack_waiters", self._quick_ack_count, unit="count")

    def _handle_quick_ack(self, token: int) -> None:
        """Consume one ACK waiter and invoke its callback without completing its RPC.

        Args:
            token: Opaque token carried by Telegram's quick-ACK transport frame.
        """
        waiter = self._take_quick_ack(token)
        if waiter is None:
            reason = self._quick_ack_history.get(token, "unknown")
            record_metric("sender.quick_ack_ignored", 1, attributes={"reason": reason})
            return
        self._remember_quick_ack(token, "duplicate")
        record_metric("sender.quick_ack_waiters", self._quick_ack_count, unit="count")
        pending = waiter.pending
        if pending.future.done() or pending.quick_ack_received:
            record_metric("sender.quick_ack_ignored", 1, attributes={"reason": "stale"})
            return
        pending.quick_ack_received = True
        latency_ms = max(0.0, (time.perf_counter() - waiter.sent_at) * 1000)
        receipt = QuickAckReceipt(token=token, latency_ms=latency_ms, attempt=waiter.attempt)
        record_metric("sender.quick_ack_latency", latency_ms, unit="ms")
        record_metric("sender.quick_acks", 1)
        callback = pending.quick_ack_callback
        if callback is None:
            return
        try:
            callback(receipt)
        except Exception as exc:
            record_metric("sender.quick_ack_callback_errors", 1, attributes={"error_type": type(exc).__name__})

    def _remove_quick_acks_for_transport(self, transport: Transport) -> None:
        """Discard quick-ACK waiters tied to a closing transport instance.

        Args:
            transport: Closing connection whose receipt tokens can no longer
                arrive meaningfully.
        """
        for waiters in tuple(self._quick_acks.values()):
            for waiter in (waiters,) if isinstance(waiters, QuickAckWaiter) else tuple(waiters):
                if waiter.transport is transport:
                    self._discard_quick_ack_waiter(waiter)

    def _take_quick_ack(self, token: int, target: QuickAckWaiter | None = None) -> QuickAckWaiter | None:
        """Detach a token's oldest registration or a specific cancelled attempt.

        Args:
            token: Quick-ACK token shared by any colliding registrations.
            target: Exact attempt to discard, or None to consume the oldest receipt.
        """
        current = self._quick_acks.get(token)
        if current is None:
            return None
        if isinstance(current, QuickAckWaiter):
            if target is not None and current is not target:
                return None
            waiter = current
            del self._quick_acks[token]
        else:
            if target is None:
                waiter = current.popleft()
            else:
                try:
                    current.remove(target)
                except ValueError:
                    return None
                waiter = target
            if len(current) == 1:
                self._quick_acks[token] = current[0]
        waiter.pending.quick_ack_waiter = None
        self._quick_ack_count -= 1
        return waiter

    def _discard_quick_ack_waiter(self, waiter: QuickAckWaiter) -> None:
        """Unregister one receipt waiter and retain a bounded stale-token record.

        Args:
            waiter: Registration to remove from both token and pending indexes.
        """
        if self._take_quick_ack(waiter.token, waiter) is None:
            return
        self._remember_quick_ack(waiter.token, "stale")
        record_metric("sender.quick_ack_waiters", self._quick_ack_count, unit="count")

    def _remember_quick_ack(self, token: int, reason: str) -> None:
        """Remember a terminal token classification in the bounded ACK history.

        Args:
            token: Receipt token to classify for duplicate/stale diagnostics.
            reason: Short terminal classification such as ``duplicate`` or
                ``stale``.
        """
        self._quick_ack_history[token] = reason
        self._quick_ack_history.move_to_end(token)
        while len(self._quick_ack_history) > _QUICK_ACK_HISTORY_LIMIT:
            self._quick_ack_history.popitem(last=False)

    def _quick_ack_waiter_count(self) -> int:
        """Return the number of active quick-ACK waiter registrations."""
        return self._quick_ack_count

    async def _reconnect(self, *, failed_transport: Transport | None = None) -> None:
        """Replace a failed transport with paced exponential-backoff connection attempts.

        The connect lock collapses concurrent recovery attempts. It avoids closing
        a healthy replacement installed by another task and gives young failed
        connections a configurable cooldown before retrying.

        Args:
            failed_transport: Transport that triggered recovery. A healthy
                replacement installed by another task causes this call to return
                without disrupting that replacement.
        """
        started = time.perf_counter()
        async with self._connect_lock:
            if self._closing:
                return
            current = self._transport
            if current is not None and current is not failed_transport and current.is_connected:
                # Keep the healthy replacement opened by another task so send and receive recovery do not repeatedly close each other's connections
                record_metric("sender.reconnect_skipped", 1)
                return
            if self._reconnect_cooldown > 0 and time.monotonic() - self._last_connect_time < RECONNECT_FLAP_WINDOW:
                # Pace failures within the flap window to avoid repeated immediate reconnects after short-lived connections
                record_metric("sender.reconnect_cooldowns", 1)
                await asyncio.sleep(self._reconnect_cooldown)
                if self._closing:
                    return
            await self._close_transport()
            if self._reconnect_attempts == 0:
                raise TransportClosed("connection retries disabled")
            delay = self.transport_config.reconnect_backoff_initial
            last_error: Exception | None = None
            for attempt in range(self._reconnect_attempts):
                if self._closing:
                    return
                try:
                    self._transport = await open_transport(
                        self.endpoint, self.transport_config, connector=self._connector
                    )
                    if self._closing:
                        await self._close_transport()
                        return
                    self.connection_initialized = False
                    self._last_connect_time = time.monotonic()
                    if self._http_session_active:
                        self._start_http_wait(self._transport)
                    record_metric("sender.reconnects", 1, attributes={"attempts": attempt + 1})
                    _emit_sender_event(
                        "sender.reconnect",
                        started,
                        outcome="success",
                        attempts=attempt + 1,
                        host=self.endpoint.host,
                        port=self.endpoint.port,
                    )
                    return
                except Exception as exc:
                    last_error = exc
                    record_metric(
                        "sender.reconnect_errors",
                        1,
                        attributes={"error_type": type(exc).__name__, "attempt": attempt + 1},
                    )
                    if attempt + 1 < self._reconnect_attempts:
                        await asyncio.sleep(delay)
                        delay = min(delay * 2, self.transport_config.reconnect_backoff_max)
            if last_error is not None:
                _emit_sender_event(
                    "sender.reconnect",
                    started,
                    outcome="error",
                    attempts=self._reconnect_attempts,
                    error_type=type(last_error).__name__,
                )
                raise last_error


def _corrects_clock(body: object) -> bool:
    """Identify service notices that can establish server time after correlation.

    Args:
        body: Decoded service or API message.
    """
    return isinstance(body, BadServerSalt) or (isinstance(body, BadMsgNotification) and body.error_code in {16, 17})


def _emit_sender_event(event: str, started: float, *, outcome: str, **fields: object) -> None:
    """Record sender duration metrics and emit one structured observability event.

    Args:
        event: Stable sender event name used for metrics and logs.
        started: Monotonic operation-start timestamp used to derive duration.
        outcome: Result classification controlling metric/log attributes.
        **fields: Additional structured, already-safe event attributes.
    """
    level = logging.ERROR if outcome == "error" else logging.DEBUG
    metrics_enabled = get_metrics_sink() is not None
    if not metrics_enabled and not _LOGGER.isEnabledFor(level):
        return
    duration_ms = (time.perf_counter() - started) * 1000
    if metrics_enabled:
        record_metric(f"{event}.duration", duration_ms, unit="ms", attributes={"outcome": outcome})
    emit_event(_LOGGER, level, event, outcome=outcome, duration_ms=duration_ms, **fields)


async def _unpack_gzip(body: GzipPacked, *, max_output_size: int) -> bytes:
    """Unpack gzip inline, or in a worker thread when compressed input is at least 64 KiB.

    Args:
        body: Decoded gzip wrapper whose packed bytes determine thread offload.
        max_output_size: Maximum accepted decompressed byte count.
    """
    unpack = partial(_unpack_gzip_bounded, bytes(body.packed_data), max_output_size=max_output_size)
    if len(body.packed_data) >= _GZIP_THREAD_THRESHOLD_BYTES:
        return await asyncio.to_thread(unpack)
    return unpack()


def _unpack_gzip_bounded(packed_data: bytes, *, max_output_size: int) -> bytes:
    """Decompress gzip members and reject combined output above the configured limit.

    Args:
        packed_data: Complete gzip stream bytes.
        max_output_size: Maximum accepted decompressed byte count.

    Raises:
        ProtocolValidationError: The member is malformed, truncated or expands beyond the bound.
    """
    return GzipPacked(packed_data).unpack(max_output_size=max_output_size)


@dataclass(slots=True)
class _IncomingBudget:
    """Bound cumulative gzip output and decoded container entries for one receive tree.

    Attributes:
        remaining_output_size: Unspent gzip output allowance, separate from bounded wire bytes.
        remaining_messages: Unreserved container entries across all nested branches.
    """

    remaining_output_size: int
    remaining_messages: int = _MAX_INCOMING_CONTAINER_MESSAGES

    def decode_body(self, data: bytes | memoryview, *, container_depth: int) -> object:
        """Reserve declared container entries before the decoder materializes them.

        Args:
            data: Encoded service or application message body.
            container_depth: Number of enclosing containers on this branch.
        """
        if len(data) < 4 or len(data) % 4:
            raise ProtocolValidationError("body_length")
        constructor = _CONSTRUCTOR.unpack_from(data)[0]
        if constructor == _MSG_COPY_ID and container_depth > 1:
            raise ProtocolValidationError("nested_message_container")
        if len(data) >= 8 and constructor == _MSG_CONTAINER_ID:
            if container_depth:
                raise ProtocolValidationError("nested_message_container")
            count = int.from_bytes(data[4:8], "little", signed=True)
            if count > self.remaining_messages:
                raise ProtocolValidationError(
                    "container_message_limit", context={"maximum": _MAX_INCOMING_CONTAINER_MESSAGES}
                )
            if count > 0:
                self.remaining_messages -= count
        return _decode_message_body(data, constructor)

    async def unpack(self, body: GzipPacked) -> bytes:
        """Limit expansion to the remaining allowance and charge all intermediate output.

        Args:
            body: Gzip wrapper from a service body or RPC result.
        """
        if self.remaining_output_size <= 0:
            raise ProtocolValidationError("gzip_payload_too_large", context={"maximum": self.remaining_output_size})
        result = await _unpack_gzip(body, max_output_size=self.remaining_output_size)
        self.remaining_output_size -= len(result)
        return result


async def _unpack_rpc_result(body: RpcResult, *, budget: _IncomingBudget, gzip_depth: int = 0) -> RpcResult:
    """Validate and unpack result-level gzip before committing any receive-batch effects.

    Args:
        body: RPC result whose encoded value may begin with a gzip wrapper.
        budget: Shared receive-tree output and container-entry allowance.
        gzip_depth: Wrappers already traversed in the enclosing message or container.
    """
    result = body.result
    while True:
        if isinstance(result, (bytes, memoryview)):
            if len(result) < 4 or len(result) % 4:
                raise ProtocolValidationError("rpc_result_length")
            if _CONSTRUCTOR.unpack_from(result)[0] != _GZIP_PACKED_ID:
                break
        elif not isinstance(result, GzipPacked):
            break
        gzip_depth += 1
        if gzip_depth > _MAX_GZIP_WRAPPER_DEPTH:
            raise ProtocolValidationError("gzip_wrapper_depth", context={"maximum": _MAX_GZIP_WRAPPER_DEPTH})
        packed = (
            result
            if isinstance(result, GzipPacked)
            else cast(GzipPacked, _decode_message_body(result, _GZIP_PACKED_ID))
        )
        result = await budget.unpack(packed)
    return body if result is body.result else RpcResult(body.req_msg_id, result)


def _expected_pong_ping_id(body: bytes | object) -> int | None:
    """Extract a raw supported ping request's correlation identifier.

    Args:
        body: Public request body, either encoded service bytes or an already decoded object.

    Returns:
        The ping identifier for ``ping`` and ``ping_delay_disconnect`` bodies, otherwise ``None``.
    """
    if isinstance(body, bytes | bytearray | memoryview) and bytes(body[:4]) not in {
        b"\xec\x77\xbe\x7a",
        b"\x8c\x7b\x42\xf3",
    }:
        return None
    try:
        decoded = (
            decode_message_body(bytes(body) if isinstance(body, bytearray) else body)
            if isinstance(body, bytes | bytearray | memoryview)
            else body
        )
    except ValueError:
        return None
    if isinstance(decoded, tuple) and len(decoded) >= 2 and decoded[0] in {"ping", "ping_delay_disconnect"}:
        ping_id = decoded[1]
        return ping_id if isinstance(ping_id, int) else None
    return None


def _compact_reply(view: memoryview) -> memoryview:
    """Keep small results and queued updates from retaining a large sibling's entire container.

    Args:
        view: Decoded body or RPC result that can outlive the receive batch.
    """
    owner = view.obj
    if (
        len(view) <= _SMALL_REPLY_LIMIT
        and isinstance(owner, (bytes, bytearray))
        and len(owner) >= _SMALL_REPLY_LIMIT
        and len(view) * 8 <= len(owner)
    ):
        return memoryview(bytes(view))
    return view


def _message_body_bytes(body: bytes | bytearray | memoryview | object) -> bytes | memoryview:
    """Return existing body buffers as bytes or views, serializing objects as needed.

    Args:
        body: Existing byte buffer or serializable TL object to normalize.
    """
    if isinstance(body, bytes | memoryview):
        return body
    if isinstance(body, bytearray):
        return memoryview(body)
    return encode_message_body(body)


def _ambiguous_rpc_result(pending: PendingRequest, *, error: BaseException | None = None) -> AmbiguousRpcResult:
    """Describe an unsafe request whose transport loss leaves server execution unknown.

    Args:
        pending: Request record containing the type descriptor and attempt count.
        error: Optional underlying transport/recovery error to add as context.
    """
    context: dict[str, object] = {"attempts": pending.attempts}
    if error is not None:
        context["error_type"] = type(error).__name__
    return AmbiguousRpcResult(request=_request_descriptor(pending.body), context=context)


def _request_descriptor(body: bytes | object) -> str:
    """Return a stable request type label, unwrapping common ``query`` wrappers.

    Args:
        body: Encoded request bytes or wrapped/serializable request object.
    """
    current = body
    while True:
        query = getattr(current, "query", None)
        if query is None or query is current:
            break
        current = query
    qualname = getattr(type(current), "QUALNAME", None)
    return str(qualname) if qualname else type(current).__name__


def _normalize_protocol_validation_error(exc: ValueError) -> ProtocolValidationError:
    """Map low-level decode text to a stable protocol-validation reason code.

    Args:
        exc: Decoder validation error whose message selects the stable reason.
    """
    message = str(exc)
    if "auth_key_id" in message:
        reason = "auth_key_id"
    elif "msg_key" in message:
        reason = "msg_key"
    elif "padding" in message:
        reason = "padding"
    elif "length" in message:
        reason = "body_length"
    else:
        reason = "malformed_envelope"
    return ProtocolValidationError(reason)
