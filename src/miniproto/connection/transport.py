"""Asyncio stream transports, proxy negotiation, deadlines and MTProto framing."""

from __future__ import annotations

import asyncio
import base64
import logging
import socket as socket_module
import ssl
import time
import unicodedata
from collections import deque
from collections.abc import Awaitable, Callable
from contextlib import suppress
from dataclasses import dataclass, field, replace
from typing import TYPE_CHECKING, Protocol
from urllib.parse import unquote, urlsplit

from miniproto.config import TransportConfig
from miniproto.errors import ProtocolValidationError, TransportFlood
from miniproto.observability import emit_event, get_logger, get_metrics_sink, record_metric

if TYPE_CHECKING:
    from miniproto.connection.framing import FrameEvent, QuickAckFrame, TransportFrameCodec
    from miniproto.connection.obfuscation import ObfuscatedStream
    from miniproto.session.models import DCOption


class TransportError(ConnectionError):
    """Raised when an MTProto transport cannot complete an operation.

    Attributes:
        code: Absolute Telegram transport error code for a framed error, or ``None`` for a local failure.
    """

    def __init__(self, *args: object, code: int | None = None) -> None:
        """Preserve the connection error arguments and any server-supplied code

        Args:
            *args: Connection error arguments forwarded to the base exception.
            code: Positive Telegram transport status, or None for a local transport failure.
        """
        super().__init__(*args)
        self.code = code


class TransportClosed(TransportError):
    """Raised when a transport operation is attempted on a closed connection."""


class TransportTimeout(TransportError, TimeoutError):
    """Raised when a transport read or write exceeds its configured deadline."""


@dataclass(frozen=True, slots=True)
class ConnectionEndpoint:
    """Validated TCP destination for an MTProto transport.

    Args:
        host: DNS name or IP address to connect to; it must not be empty.
        port: TCP port in the inclusive range 1 through 65535.
        dc_id: Optional logical Telegram DC for MTProxy routing and TLS web host selection.
        test_mode: Whether to address Telegram's isolated test environment.
        media_only: Whether this is a dedicated media route rather than an ordinary or CDN endpoint.
        this_port_only: Whether Telegram prohibits connecting to this address on another port.
        secret: Per-route transport key material for obfuscated-only endpoints, omitted from diagnostics.

    Raises:
        ValueError: If either endpoint component is invalid.
    """

    host: str
    port: int
    dc_id: int | None = None
    test_mode: bool = False
    media_only: bool = False
    this_port_only: bool = False
    secret: bytes | None = field(default=None, repr=False)

    @classmethod
    def from_dc(cls, option: DCOption, *, test_mode: bool) -> ConnectionEndpoint:
        """Carry the selected address, port and Telegram routing constraints through key exchange and reconnects

        Args:
            option: Selected MTProto datacenter route.
            test_mode: Whether to use Telegram test servers.
        """
        return cls(
            option.ip_address,
            option.port,
            dc_id=option.id,
            test_mode=test_mode,
            media_only=option.media_only and not option.cdn,
            this_port_only=option.this_port_only,
            secret=option.secret if option.tcpo_only else None,
        )

    def __post_init__(self) -> None:
        """Validate the frozen endpoint values after dataclass initialization."""
        if not self.host:
            raise ValueError("endpoint host must not be empty")
        if any(char.isspace() or unicodedata.category(char) == "Cc" for char in self.host):
            raise ValueError("endpoint host contains whitespace or control characters")
        if isinstance(self.port, bool) or not isinstance(self.port, int) or not 0 < self.port < 65536:
            raise ValueError("endpoint port must be between 1 and 65535")
        if self.dc_id is not None and (type(self.dc_id) is not int or self.dc_id <= 0):
            raise ValueError("endpoint dc_id must be a positive integer")
        if self.secret is not None:
            object.__setattr__(self, "secret", bytes(self.secret))


class Transport(Protocol):
    """Asynchronous MTProto framed-byte transport contract.

    Implementations are lifecycle-managed: callers connect before I/O and close
    when finished. A received quick ACK is transport metadata, not an RPC reply.
    """

    @property
    def is_connected(self) -> bool:
        """Whether this instance can currently perform framed I/O."""
        ...

    async def connect(self) -> None:
        """Open the underlying stream and initialize framing state."""
        ...

    async def send(self, payload: bytes, *, quick_ack: bool = False) -> None:
        """Frame and send a payload, optionally requesting a quick acknowledgement.

        Args:
            payload: Unframed bounded MTProto packet bytes to transmit.
            quick_ack: Whether to request a transport quick ACK for this packet.
        """
        ...

    async def recv(self) -> bytes | QuickAckFrame:
        """Return the next payload or quick acknowledgement in wire order.

        One task must own receiving: ``asyncio.StreamReader`` rejects concurrent
        reads on the same stream, so implementations cannot safely multiplex
        simultaneous ``recv`` calls.
        """
        ...

    async def close(self) -> None:
        """Close the stream and release any background connection resources."""
        ...


StreamPair = tuple[asyncio.StreamReader, asyncio.StreamWriter]
StreamConnector = Callable[[ConnectionEndpoint, TransportConfig], Awaitable[StreamPair]]
_LOGGER = get_logger("connection.transport")
# 16 MiB/s at roughly 100 ms RTT needs roughly 2 MiB of TCP window, so request at least 1 MiB per direction and allow for kernel adjustments
_MIN_SOCKET_BUFFER_BYTES = 1024 * 1024
# Small writes skip drain()/timeout allocation while buffered data stays below this threshold, retaining backpressure for 512 KiB upload parts
_WRITE_DRAIN_THRESHOLD_BYTES = 256 * 1024
# Use one vectored stream write for media packets, keeping small writes on the cheaper contiguous path
_VECTORED_WRITE_MIN_BYTES = 64 * 1024
# Bound the queue for bursts of tiny frames, then read larger chunks while filling a media packet
_SOCKET_READ_SIZE = 64 * 1024
_MEDIA_READ_SIZE = 256 * 1024


async def default_stream_connector(endpoint: ConnectionEndpoint, config: TransportConfig) -> StreamPair:
    """Open the configured direct or proxied TCP stream.

    Args:
        endpoint: Remote MTProto host and port.
        config: Transport settings; ``connect_timeout`` bounds the complete
            socket/proxy operation and ``proxy`` selects direct, HTTP CONNECT,
            or SOCKS5 connection setup.

    Returns:
        The connected asyncio reader/writer pair. The caller owns closing it.

    Raises:
        TransportTimeout: If connection setup exceeds ``connect_timeout``.
        TransportError: If socket setup fails or proxy negotiation rejects the
            target.
    """
    started = time.perf_counter()
    try:
        async with asyncio.timeout(config.connect_timeout):
            pair = (
                await _open_proxy_connection(endpoint, config.proxy)
                if config.proxy is not None
                else await asyncio.open_connection(endpoint.host, endpoint.port)
            )
    except TimeoutError as exc:
        _emit_transport_event(
            "transport.connect",
            started,
            outcome="error",
            error_type="TransportTimeout",
            host=endpoint.host,
            port=endpoint.port,
        )
        raise TransportTimeout("transport connect timed out") from exc
    except (OSError, EOFError, asyncio.LimitOverrunError, ValueError) as exc:
        _emit_transport_event(
            "transport.connect",
            started,
            outcome="error",
            error_type=type(exc).__name__,
            host=endpoint.host,
            port=endpoint.port,
        )
        raise TransportError(f"transport connect failed: {exc}") from exc
    _emit_transport_event(
        "transport.connect", started, outcome="success", host=endpoint.host, port=endpoint.port, mode=config.mode
    )
    return pair


@dataclass(frozen=True, slots=True)
class _ProxyConfig:
    """Normalized internal proxy endpoint and optional decoded credentials.

    Args:
        scheme: Lowercase proxy scheme selected from the parsed URL.
        host: Proxy DNS name or IP address.
        port: Explicit or scheme-default proxy TCP port.
        username: URL-decoded username, if basic/SOCKS authentication is used.
        password: URL-decoded password, if supplied with the username.
    """

    scheme: str
    host: str
    port: int
    username: str | None = None
    password: str | None = None


async def _open_proxy_connection(endpoint: ConnectionEndpoint, proxy_url: str) -> StreamPair:
    """Open a proxy socket, negotiate a tunnel and close it if negotiation fails.

    Args:
        endpoint: Final MTProto destination requested through the proxy.
        proxy_url: HTTP CONNECT or SOCKS5 URL with optional credentials. ``https`` verifies TLS to the proxy before CONNECT, ``http`` uses plain TCP, and ``socks`` and ``socks5`` select SOCKS5.
    """
    proxy = _parse_proxy_url(proxy_url)
    if proxy.scheme == "https":
        reader, writer = await asyncio.open_connection(proxy.host, proxy.port, ssl=ssl.create_default_context(), server_hostname=proxy.host)  # fmt: skip
    else:
        reader, writer = await asyncio.open_connection(proxy.host, proxy.port)
    try:
        if proxy.scheme in {"http", "https"}:
            await _handshake_http_connect(reader, writer, endpoint, proxy)
        else:
            await _handshake_socks5(reader, writer, endpoint, proxy)
    except BaseException:
        if proxy.scheme == "https":
            # Failed TLS tunnels must not wait for the proxy's close-notify response
            writer.transport.abort()
        else:
            writer.close()
        with suppress(Exception):
            await writer.wait_closed()
        raise
    return reader, writer


def _parse_proxy_url(proxy_url: str) -> _ProxyConfig:
    """Parse a proxy URL and apply SOCKS/HTTP/HTTPS default ports.

    Args:
        proxy_url: User-configured proxy URL to normalize.
    """
    parsed = urlsplit(proxy_url)
    if not parsed.scheme or parsed.hostname is None:
        raise TransportError("proxy must be a URL such as socks5://host:1080 or http://host:8080")
    if parsed.scheme not in {"http", "https", "socks5", "socks"}:
        raise TransportError(f"unsupported proxy scheme: {parsed.scheme}")
    default_port = 1080 if parsed.scheme in {"socks", "socks5"} else 443 if parsed.scheme == "https" else 8080
    port = parsed.port
    if port == 0:
        raise TransportError("proxy port must be between 1 and 65535")
    return _ProxyConfig(
        scheme=parsed.scheme.casefold(),
        host=parsed.hostname,
        port=default_port if port is None else port,
        username=None if parsed.username is None else unquote(parsed.username),
        password=None if parsed.password is None else unquote(parsed.password),
    )


async def _handshake_http_connect(
    reader: asyncio.StreamReader, writer: asyncio.StreamWriter, endpoint: ConnectionEndpoint, proxy: _ProxyConfig
) -> None:
    """Issue HTTP CONNECT with optional Basic credentials and require a successful final response.

    Args:
        reader: Connected proxy stream used to read the HTTP response headers.
        writer: Connected proxy stream used to send CONNECT and optional Basic
            credentials.
        endpoint: Final host and port placed in the CONNECT target.
        proxy: Normalized scheme, host, port and optional credentials.
    """
    authority_host = f"[{endpoint.host}]" if ":" in endpoint.host else endpoint.host.encode("idna").decode("ascii")
    target = f"{authority_host}:{endpoint.port}"
    lines = [f"CONNECT {target} HTTP/1.1", f"Host: {target}", "Proxy-Connection: Keep-Alive"]
    if proxy.username is not None:
        password = proxy.password or ""
        token = base64.b64encode(f"{proxy.username}:{password}".encode()).decode("ascii")
        lines.append(f"Proxy-Authorization: Basic {token}")
    request = ("\r\n".join(lines) + "\r\n\r\n").encode("ascii")
    writer.write(request)
    await writer.drain()
    while True:
        response = await reader.readuntil(b"\r\n\r\n")
        parts = response.partition(b"\r\n")[0].split(maxsplit=2)
        if len(parts) < 2 or parts[0] not in {b"HTTP/1.0", b"HTTP/1.1"} or len(parts[1]) != 3 or not parts[1].isdigit():
            raise TransportError("http proxy CONNECT failed: invalid HTTP status line")
        status = int(parts[1])
        if 200 <= status < 300:
            return
        if not 100 <= status < 200 or status == 101:
            raise TransportError(f"http proxy CONNECT failed with status {status}")


async def _handshake_socks5(
    reader: asyncio.StreamReader, writer: asyncio.StreamWriter, endpoint: ConnectionEndpoint, proxy: _ProxyConfig
) -> None:
    """Negotiate SOCKS5 authentication and CONNECT to the requested endpoint.

    Args:
        reader: Connected SOCKS proxy stream used for method/response bytes.
        writer: Connected SOCKS proxy stream used for negotiation and CONNECT.
        endpoint: Final MTProto host and port encoded in the SOCKS request.
        proxy: Normalized proxy credentials and connection metadata.
    """
    wants_auth = proxy.username is not None
    methods = b"\x00\x02" if wants_auth else b"\x00"
    writer.write(b"\x05" + bytes([len(methods)]) + methods)
    await writer.drain()
    version, method = await reader.readexactly(2)
    if version != 5 or method == 0xFF:
        raise TransportError("socks5 proxy did not accept an authentication method")
    if method == 2:
        if proxy.username is None:
            raise TransportError("socks5 proxy unexpectedly requested username authentication")
        username = proxy.username.encode()
        password = (proxy.password or "").encode()
        if not 1 <= len(username) <= 255 or not 1 <= len(password) <= 255:
            raise TransportError("socks5 proxy username and password must each be 1 to 255 bytes")
        writer.write(b"\x01" + bytes([len(username)]) + username + bytes([len(password)]) + password)
        await writer.drain()
        auth_version, status = await reader.readexactly(2)
        if auth_version != 1 or status != 0:
            raise TransportError("socks5 proxy authentication failed")
    elif method != 0:
        raise TransportError(f"socks5 proxy selected unsupported authentication method {method}")
    address_type, address = _socks5_address(endpoint.host)
    writer.write(b"\x05\x01\x00" + bytes([address_type]) + address + int(endpoint.port).to_bytes(2, "big"))
    await writer.drain()
    header = await reader.readexactly(4)
    if header[0] != 5 or header[2] != 0:
        raise TransportError("socks5 proxy returned an invalid response")
    if header[1] != 0:
        raise TransportError(f"socks5 proxy CONNECT failed with status {header[1]}")
    await _read_socks5_bound_address(reader, header[3])


def _socks5_address(host: str) -> tuple[int, bytes]:
    """Encode an IP literal or IDNA hostname using SOCKS5 address notation.

    Args:
        host: Final destination hostname or IPv4/IPv6 literal.
    """
    for family, address_type in ((socket_module.AF_INET, 1), (socket_module.AF_INET6, 4)):
        with suppress(OSError):
            return address_type, socket_module.inet_pton(family, host)
    encoded = host.encode("idna")
    if len(encoded) > 255:
        raise TransportError("socks5 proxy target host is too long")
    return 3, bytes([len(encoded)]) + encoded


async def _read_socks5_bound_address(reader: asyncio.StreamReader, address_type: int) -> None:
    """Consume the variable-length bound-address part of a SOCKS5 response.

    Args:
        reader: Proxy stream positioned after the four-byte SOCKS5 response header, before its bound address.
        address_type: SOCKS5 address-family tag that determines bytes to discard.
    """
    if address_type == 1:
        await reader.readexactly(4)
    elif address_type == 4:
        await reader.readexactly(16)
    elif address_type == 3:
        length = (await reader.readexactly(1))[0]
        await reader.readexactly(length)
    else:
        raise TransportError(f"socks5 proxy returned unsupported address type {address_type}")
    await reader.readexactly(2)


async def open_transport(
    endpoint: ConnectionEndpoint, config: TransportConfig, *, connector: StreamConnector | None = None
) -> Transport:
    """Construct, connect and return the transport matching ``config.mode``.

    Args:
        endpoint: Remote MTProto destination.
        config: Framing, timeout, proxy and reconnection transport settings.
        connector: Optional stream factory for custom networking or tests. It
            defaults to :func:`default_stream_connector`.

    Returns:
        A connected TCP or WebSocket transport using the selected framing, or an HTTP transport using POST boundaries.

    Raises:
        ValueError: If ``config.mode`` is not a supported transport mode.
        TransportTimeout: If connection setup exceeds its configured deadline.
        TransportError: If opening the stream or proxy tunnel fails.
    """
    if config.protocol in {"http", "https"}:
        from miniproto.connection.http import HttpTransport

        http = HttpTransport(endpoint, config, connector=connector)
        await http.connect()
        return http
    secret = endpoint.secret
    if config.proxy is not None and config.proxy.lower().startswith("mtproxy://"):
        from miniproto.connection.obfuscation import mtproxy_address

        _, secret = mtproxy_address(config.proxy)
    if secret is not None and len(secret) == 17:
        config = replace(config, mode="tcp_padded_intermediate")
    match config.mode:
        case "tcp_abridged":
            from miniproto.connection.tcp_abridged import TcpAbridgedTransport

            transport: Transport = TcpAbridgedTransport(endpoint, config, connector=connector)
        case "tcp_intermediate":
            from miniproto.connection.tcp_intermediate import TcpIntermediateTransport

            transport = TcpIntermediateTransport(endpoint, config, connector=connector)
        case "tcp_padded_intermediate":
            from miniproto.connection.tcp_intermediate import TcpPaddedIntermediateTransport

            transport = TcpPaddedIntermediateTransport(endpoint, config, connector=connector)
        case "tcp_full":
            from miniproto.connection.tcp_full import TcpFullTransport

            transport = TcpFullTransport(endpoint, config, connector=connector)
        case _:
            raise ValueError(f"unsupported transport mode: {config.mode!r}")
    await transport.connect()
    return transport


class StreamTransportBase:
    """Shared asyncio-stream implementation for framed MTProto TCP transports.

    Subclasses select the mode and optional initial handshake tag. The instance
    owns one read-watchdog task while connected. Exactly one task must own
    ``recv``/``read_event``: ``asyncio.StreamReader`` rejects concurrent reads on
    the same stream. Sends use asyncio's stream write ordering.
    """

    handshake_tag: bytes = b""
    transport_mode: str | None = None

    def __init__(
        self,
        endpoint: ConnectionEndpoint,
        config: TransportConfig,
        *,
        connector: StreamConnector | None = None,
        server_side: bool = False,
    ) -> None:
        """Configure a disconnected framed stream transport.

        Args:
            endpoint: Remote TCP destination.
            config: Framing limits and connect/read/write deadlines.
            connector: Optional asynchronous stream factory. Defaults to the
                direct/proxy connector.
            server_side: Decode incoming quick-ACK request flags as server-side
                metadata instead of client receipts.

        Notes:
            No network I/O occurs until :meth:`connect`; a fresh codec is
            created on every reconnection to discard partial previous framing.
        """
        from miniproto.connection.framing import create_frame_codec

        self.endpoint = endpoint
        self.config = config
        self._connector = connector or default_stream_connector
        self._server_side = server_side
        mode = self.transport_mode or config.mode
        self._frame_codec: TransportFrameCodec = create_frame_codec(
            mode, max_payload_size=config.max_payload_size, server_side=server_side
        )
        self._frame_events: deque[bytes | FrameEvent] = deque()
        self._reader: asyncio.StreamReader | None = None
        self._writer: asyncio.StreamWriter | None = None
        self._lifecycle_lock = asyncio.Lock()
        self._closed = True
        self._obfuscation: ObfuscatedStream | None = None
        self._last_read_activity = 0.0
        self._reads_waiting = 0
        self._read_timed_out = False
        self._watchdog_task: asyncio.Task[None] | None = None

    @property
    def is_connected(self) -> bool:
        """Return whether a non-closing writer is active for this transport."""
        return not self._closed and self._writer is not None and not self._writer.is_closing()

    async def connect(self) -> None:
        """Open the stream, reset framing, start deadline monitoring and handshake.

        This is idempotent while a writer remains connected. Reconnection clears
        any partial frame state and replaces the watchdog task.

        Raises:
            TransportTimeout: If the connector or initial framing handshake times out.
            TransportError: If stream or proxy setup fails.
        """
        async with self._lifecycle_lock:
            await self._connect()

    async def _connect(self) -> None:
        """Replace a closed stream and send the negotiated client tag while holding the lifecycle lock"""
        started = time.perf_counter()
        if self.is_connected:
            return
        if self._writer is not None:
            await self._close()
        self._reset_frame_codec()
        try:
            async with asyncio.timeout(self.config.connect_timeout):
                config = self.config
                self._obfuscation = None
                mtproxy = config.proxy is not None and config.proxy.lower().startswith("mtproxy://")
                websocket = config.protocol in {"ws", "wss"}
                if websocket:
                    from miniproto.connection._web import open_web_stream

                    self._reader, self._writer = await open_web_stream(self.endpoint, config, self._connector)
                elif mtproxy and config.proxy is not None:
                    from miniproto.connection.obfuscation import mtproxy_address

                    if self.endpoint.dc_id is None:
                        raise TransportError("MTProxy requires a logical Telegram datacenter ID")
                    proxy, _ = mtproxy_address(config.proxy)
                    self._reader, self._writer = await self._connector(proxy, replace(config, proxy=None))
                else:
                    self._reader, self._writer = await self._connector(self.endpoint, config)
                _apply_socket_options(self._writer)
                if not self._server_side and (
                    config.obfuscated or websocket or mtproxy or self.endpoint.secret is not None
                ):
                    from miniproto.connection.obfuscation import ObfuscatedStream

                    stream = ObfuscatedStream(self.endpoint, config, self.handshake_tag)
                    await self._write_raw(stream.preamble)
                    self._obfuscation = stream
                elif self.handshake_tag and not self._server_side:
                    await self._write_raw(self.handshake_tag)
        except BaseException as exc:
            writer = self._writer
            self._reader = None
            self._writer = None
            if writer is not None and isinstance(exc, TimeoutError | asyncio.CancelledError):
                writer.transport.abort()
            elif writer is not None:
                writer.close()
                with suppress(Exception):
                    await writer.wait_closed()
            if isinstance(exc, TimeoutError) and not isinstance(exc, TransportTimeout):
                raise TransportTimeout("transport connect timed out") from exc
            raise
        self._closed = False
        self._read_timed_out = False
        self._reads_waiting = 0
        self._last_read_activity = time.monotonic()
        self._watchdog_task = asyncio.create_task(self._watchdog_loop())
        _emit_transport_event(
            "transport.open",
            started,
            outcome="success",
            mode=self.config.mode,
            host=self.endpoint.host,
            port=self.endpoint.port,
        )

    async def send(self, payload: bytes, *, quick_ack: bool = False) -> None:
        """Frame and write one MTProto packet.

        Args:
            payload: Unframed packet bytes no larger than ``max_payload_size``.
            quick_ack: Request Telegram's early transport acknowledgement when
                the selected framing mode supports it; it does not wait for one.

        Raises:
            TransportClosed: If the transport is disconnected or closing.
            TransportTimeout: If write backpressure does not drain before
                ``write_timeout``.
            TransportError: If the payload is oversized or stream I/O fails.
        """
        started = time.perf_counter()
        if not self.is_connected:
            _emit_transport_event(
                "transport.send", started, outcome="error", error_type="TransportClosed", payload_bytes=len(payload)
            )
            raise TransportClosed("transport is not connected")
        if len(payload) > self.config.max_payload_size:
            _emit_transport_event(
                "transport.send", started, outcome="error", error_type="TransportError", payload_bytes=len(payload)
            )
            raise TransportError("transport payload exceeds configured maximum")
        if (
            len(payload) >= _VECTORED_WRITE_MIN_BYTES
            and type(payload) is bytes
            and type(self).encode_packet is StreamTransportBase.encode_packet
            and callable(getattr(self._writer, "writelines", None))
            and (encode_parts := getattr(self._frame_codec, "_encode_parts", None)) is not None
        ):
            await self._write_raw(encode_parts(payload, quick_ack))
        else:
            await self._write_raw(self.encode_packet(payload, quick_ack=quick_ack))
        if get_metrics_sink() is not None or _LOGGER.isEnabledFor(logging.DEBUG):
            _emit_transport_event(
                "transport.send", started, outcome="success", payload_bytes=len(payload), mode=self.config.mode
            )

    async def recv(self) -> bytes | QuickAckFrame:
        """Read and decode the next payload or quick-ACK event.

        Returns:
            The next complete unframed MTProto payload or a quick-ACK receipt.
            Negative transport frames are raised as exceptions instead.

        Raises:
            TransportClosed: If disconnected or the peer closes the stream.
            TransportTimeout: If an outstanding read sees no activity before
                ``read_timeout``; idle transports with no pending read do not
                time out.
            TransportFlood: If Telegram sends transport error 429.
            ProtocolValidationError: If the frame codec rejects malformed or oversized inbound framing.
            TransportError: If another transport error frame arrives or a custom reader returns an oversized payload.

        Notes:
            This is a single-reader operation. Do not await it concurrently with
            another ``recv``, ``read_event`` or ``read_packet`` on this stream;
            ``asyncio.StreamReader`` raises on concurrent reads.
        """
        started = time.perf_counter()
        reader = self._reader
        # A peer can send its last packet and close in the same read, drain the input even if writes have ended
        if self._closed or reader is None or self._writer is None:
            _emit_transport_event(
                "transport.recv", started, outcome="error", error_type="TransportClosed", level=logging.INFO
            )
            raise TransportClosed("transport is not connected")
        if (
            self._frame_events
            and type(self).read_packet is StreamTransportBase.read_packet
            and type(self).read_event is StreamTransportBase.read_event
        ):
            event = self._frame_events.popleft()
        else:
            event = await self._receive_event(reader, started)
        if isinstance(event, bytes):
            payload = event
        else:
            from miniproto.connection.framing import PayloadFrame, QuickAckFrame, TransportErrorFrame

            if isinstance(event, TransportErrorFrame):
                raise_transport_error_frame(event.code)
            if isinstance(event, QuickAckFrame):
                if get_metrics_sink() is not None:
                    record_metric("transport.quick_acks_received", 1, attributes={"mode": self.config.mode})
                return event
            if not isinstance(event, PayloadFrame):
                raise TransportError(f"unexpected transport frame event: {type(event).__name__}")
            payload = event.payload
        if len(payload) > self.config.max_payload_size:
            _emit_transport_event(
                "transport.recv", started, outcome="error", error_type="TransportError", payload_bytes=len(payload)
            )
            raise TransportError("transport received payload exceeds configured maximum")
        if get_metrics_sink() is not None or _LOGGER.isEnabledFor(logging.DEBUG):
            _emit_transport_event(
                "transport.recv", started, outcome="success", payload_bytes=len(payload), mode=self.config.mode
            )
        return payload

    async def _receive_event(self, reader: asyncio.StreamReader, started: float) -> bytes | FrameEvent:
        """Track an outstanding socket read and translate connection or framing failures

        Args:
            reader: Active stream, checked again after suspension to reject events from an old connection.
            started: Monotonic time at the beginning of the receive operation for error telemetry.
        """
        # One watchdog per connection enforces read deadlines without allocating a timeout context for each packet
        if self._reads_waiting == 0:
            self._last_read_activity = time.monotonic()
        self._reads_waiting += 1
        try:
            if type(self).read_packet is not StreamTransportBase.read_packet:
                event = await self.read_packet(reader)
            else:
                event = await self.read_event(reader)
        except ProtocolValidationError:
            if reader is self._reader and self._writer is not None:
                self._closed = True
                self._writer.transport.abort()
            raise
        except (asyncio.IncompleteReadError, OSError) as exc:
            if reader is not self._reader:
                raise TransportClosed("transport closed while reading") from exc
            self._closed = True
            if self._read_timed_out:
                _emit_transport_event(
                    "transport.recv", started, outcome="error", error_type="TransportTimeout", level=logging.WARNING
                )
                raise TransportTimeout("transport read timed out") from exc
            if isinstance(exc, asyncio.IncompleteReadError):
                _emit_transport_event(
                    "transport.recv", started, outcome="error", error_type="TransportClosed", level=logging.INFO
                )
                raise TransportClosed("transport closed while reading") from exc
            if isinstance(exc, TransportError):
                raise
            _emit_transport_event(
                "transport.recv", started, outcome="error", error_type=type(exc).__name__, level=logging.INFO
            )
            raise TransportClosed(f"transport read failed: {exc}") from exc
        finally:
            if reader is self._reader:
                self._reads_waiting -= 1
        if reader is not self._reader:
            raise TransportClosed("transport closed while reading")
        return event

    async def close(self) -> None:
        """Idempotently stop the watchdog, clear framing state and close the stream."""
        async with self._lifecycle_lock:
            await self._close()

    async def _close(self) -> None:
        """Close the current stream before another connection can replace it"""
        started = time.perf_counter()
        reader = self._reader
        writer = self._writer
        self._closed = True
        self._reader = None
        self._writer = None
        self._obfuscation = None
        self._frame_events.clear()
        if reader is not None and self._reads_waiting:
            reader.set_exception(TransportClosed("transport closed while reading"))
        self._reads_waiting = 0
        if writer is not None:
            writer.close()
        await self._stop_watchdog()
        if writer is None:
            return
        try:
            async with asyncio.timeout(self.config.write_timeout):
                await writer.wait_closed()
        except TimeoutError:
            writer.transport.abort()
        except (ConnectionError, RuntimeError):
            return
        _emit_transport_event("transport.close", started, outcome="success", mode=self.config.mode)

    async def _write_raw(self, payload: bytes | tuple[bytes, ...]) -> None:
        """Write already-framed bytes and apply backpressure above the fast-path bound.

        Args:
            payload: A complete wire frame or its ordered header, payload and optional trailer.
        """
        writer = self._writer
        if writer is None or writer.is_closing():
            raise TransportClosed("transport is not connected")
        try:
            if self._obfuscation is not None:
                payload = self._obfuscation.encrypt(b"".join(payload) if isinstance(payload, tuple) else payload)
            if isinstance(payload, tuple):
                writer.writelines(payload)
            else:
                writer.write(payload)
            buffered = _write_buffer_size(writer)
            if buffered is not None and buffered <= _WRITE_DRAIN_THRESHOLD_BYTES:
                return
            async with asyncio.timeout(self.config.write_timeout):
                await writer.drain()
        except TimeoutError as exc:
            if writer is self._writer:
                self._closed = True
            writer.transport.abort()
            raise TransportTimeout("transport write timed out") from exc
        except OSError as exc:
            if writer is self._writer:
                self._closed = True
            writer.close()
            raise TransportError(f"transport write failed: {exc}") from exc

    async def _watchdog_loop(self) -> None:
        """Enforce the read deadline with one timer per connection.

        Only outstanding reads count against the deadline. Incoming bytes refresh the activity timestamp, and an idle connection with no pending read does not time out.
        """
        timeout = self.config.read_timeout
        while not self._closed:
            if self._reads_waiting > 0:
                remaining = self._last_read_activity + timeout - time.monotonic()
                if remaining <= 0:
                    self._closed = True
                    self._read_timed_out = True
                    record_metric("transport.read_watchdog_timeouts", 1)
                    if self._reader is not None:
                        # A custom connector's reader may be independent of its writer
                        self._reader.set_exception(TimeoutError("transport read timed out"))
                    writer = self._writer
                    if writer is not None:
                        writer.transport.abort()
                    return
                await asyncio.sleep(remaining)
            else:
                await asyncio.sleep(timeout / 2)

    async def _stop_watchdog(self) -> None:
        """Cancel and await the owned watchdog unless it already is this task."""
        watchdog = self._watchdog_task
        self._watchdog_task = None
        if watchdog is None or watchdog.done() or watchdog is asyncio.current_task():
            return
        watchdog.cancel()
        with suppress(asyncio.CancelledError):
            await watchdog

    def encode_packet(self, payload: bytes, *, quick_ack: bool = False) -> bytes:
        """Encode one payload through the current codec without performing I/O.

        Args:
            payload: Unframed MTProto packet bytes to encode.
            quick_ack: Whether to request a mode-supported quick ACK.
        """
        return self._frame_codec.encode_packet(payload, quick_ack=quick_ack)

    async def read_event(self, reader: asyncio.StreamReader) -> bytes | FrameEvent:
        """Read until one decoded frame event is available from the internal queue.

        Args:
            reader: Sole-owner stream reader supplying this transport's wire data.

        Notes:
            The caller must not read this ``StreamReader`` concurrently through
            another ``read_event``, ``read_packet`` or ``recv`` call; asyncio
            rejects concurrent reads before framing can serialize them.
        """
        if self._frame_events:
            return self._frame_events.popleft()
        codec = self._frame_codec
        feed = None if self._server_side else getattr(codec, "feed_transport_data", None)
        if not callable(feed):
            feed = codec.feed_data
        read_size = _SOCKET_READ_SIZE
        while not self._frame_events:
            data = await reader.read(read_size)
            if codec is not self._frame_codec:
                raise TransportClosed("transport was replaced while reading")
            if not data:
                raise asyncio.IncompleteReadError(partial=b"", expected=None)
            self._last_read_activity = time.monotonic()
            if self._obfuscation is not None:
                data = self._obfuscation.decrypt(data)
            self._frame_events.extend(feed(data))
            if len(data) >= _SOCKET_READ_SIZE:
                read_size = _MEDIA_READ_SIZE
        return self._frame_events.popleft()

    async def read_packet(self, reader: asyncio.StreamReader) -> bytes:
        """Read events until a payload arrives, raising decoded error frames.

        Args:
            reader: Sole-owner stream reader containing framed peer bytes.

        Notes:
            This inherits :meth:`read_event`'s single-reader ownership rule.
        """
        from miniproto.connection.framing import PayloadFrame, TransportErrorFrame

        while True:
            event = await self.read_event(reader)
            if isinstance(event, TransportErrorFrame):
                raise_transport_error_frame(event.code)
            if isinstance(event, bytes):
                return event
            if isinstance(event, PayloadFrame):
                return event.payload

    def _reset_frame_codec(self) -> None:
        """Replace the codec and discard buffered frame events for a new stream."""
        from miniproto.connection.framing import create_frame_codec

        mode = self.transport_mode or self.config.mode
        self._frame_codec = create_frame_codec(
            mode, max_payload_size=self.config.max_payload_size, server_side=self._server_side
        )
        self._frame_events.clear()


def _apply_socket_options(writer: asyncio.StreamWriter) -> None:
    """Request TCP_NODELAY, keepalive and at least 1 MiB buffers where supported.

    Asyncio already enables TCP_NODELAY for TCP connections. Reapplying it also covers custom connectors. Buffer requests support higher throughput at longer round-trip times, but the operating system may adjust the requested sizes.

    Args:
        writer: Connected stream writer whose underlying socket is tuned when
            the event loop exposes one.
    """
    sock = writer.get_extra_info("socket")
    if sock is None:
        return
    with suppress(OSError, ValueError):
        sock.setsockopt(socket_module.IPPROTO_TCP, socket_module.TCP_NODELAY, 1)
    with suppress(OSError, ValueError):
        sock.setsockopt(socket_module.SOL_SOCKET, socket_module.SO_KEEPALIVE, 1)
    for option in (socket_module.SO_RCVBUF, socket_module.SO_SNDBUF):
        with suppress(OSError, ValueError):
            if sock.getsockopt(socket_module.SOL_SOCKET, option) < _MIN_SOCKET_BUFFER_BYTES:
                sock.setsockopt(socket_module.SOL_SOCKET, option, _MIN_SOCKET_BUFFER_BYTES)


def _write_buffer_size(writer: asyncio.StreamWriter) -> int | None:
    """Return the transport write-buffer size when exposed by this loop.

    Args:
        writer: Stream writer whose underlying transport may expose the size.
    """
    try:
        return writer.transport.get_write_buffer_size()
    except (AttributeError, OSError, RuntimeError, TypeError):
        return None


async def read_exactly_bounded(reader: asyncio.StreamReader, length: int, max_payload_size: int) -> bytes:
    """Read an exact bounded frame body from an asyncio stream.

    Raises:
        TransportError: If ``length`` is negative or exceeds the configured
            maximum before attempting allocation or a stream read.
        asyncio.IncompleteReadError: If EOF arrives before the requested bytes.

    Args:
        reader: Stream reader positioned at the requested frame body.
        length: Exact number of bytes to read after bounds validation.
        max_payload_size: Largest permitted frame body before any stream read.
    """
    if length < 0:
        raise TransportError("transport frame length cannot be negative")
    if length > max_payload_size:
        raise TransportError("transport frame length exceeds configured maximum")
    return await reader.readexactly(length)


def raise_transport_error_frame(code: int) -> None:
    """Raise the domain exception corresponding to a negative transport code.

    Code 429 becomes :class:`~miniproto.errors.TransportFlood`. Other codes become :class:`TransportError` with the absolute protocol value in ``code``.

    Args:
        code: Signed integer carried by a decoded transport error frame.
    """
    rendered = abs(int(code))
    if rendered == 404:
        raise TransportError("transport error code=404: auth key not found or invalid MTProto packet", code=rendered)
    if rendered == 429:
        raise TransportFlood(0, message="transport flood", code=429)
    if rendered == 444:
        raise TransportError("transport error code=444: invalid DC ID", code=rendered)
    raise TransportError(f"transport error code={rendered}", code=rendered)


def _emit_transport_event(
    event: str, started: float, *, outcome: str, level: int | None = None, **fields: object
) -> None:
    """Record transport duration/byte metrics and emit a redacted structured event.

    Args:
        event: Stable transport event name used for metric selection.
        started: Monotonic operation-start timestamp used to derive duration.
        outcome: Result classification included in metrics and log fields.
        level: Optional logging level; defaults from the outcome when omitted.
        **fields: Extra structured event attributes, rendered redacted in logs.
    """
    if level is None:
        level = logging.ERROR if outcome == "error" else logging.DEBUG
    metrics_enabled = get_metrics_sink() is not None
    if not metrics_enabled and not _LOGGER.isEnabledFor(level):
        return
    duration_ms = (time.perf_counter() - started) * 1000
    if metrics_enabled:
        payload_bytes = fields.get("payload_bytes")
        if isinstance(payload_bytes, int):
            metric_name = "transport.bytes_sent" if event == "transport.send" else "transport.bytes_received"
            record_metric(metric_name, payload_bytes, unit="bytes", attributes={"outcome": outcome})
        record_metric(f"{event}.duration", duration_ms, unit="ms", attributes={"outcome": outcome})
    emit_event(_LOGGER, level, event, outcome=outcome, duration_ms=duration_ms, **fields)
