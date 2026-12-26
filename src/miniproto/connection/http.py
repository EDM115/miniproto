"""Session-scoped Telegram HTTP/1.1 POSTs and long polls over plain or verified TLS streams."""

from __future__ import annotations

import asyncio
from collections.abc import Coroutine
from dataclasses import dataclass
from functools import lru_cache
from io import BytesIO
from typing import TYPE_CHECKING, Any

from miniproto.config import TransportConfig
from miniproto.connection._web import open_web_stream, web_destination
from miniproto.connection.transport import (
    ConnectionEndpoint,
    StreamConnector,
    TransportClosed,
    TransportError,
    TransportTimeout,
    default_stream_connector,
    raise_transport_error_frame,
)
from miniproto.errors import TransportFlood

if TYPE_CHECKING:
    import h11

# A slow POST must leave room for independent RPCs, with another socket reserved for http_wait
_POST_SOCKETS = 4
_READ_SIZE = 64 * 1024
_TELEGRAM_STATUS_PREFIX = b"HTTP/1.0  "


@lru_cache(maxsize=64)
def _request(host: str, path: str, length: int) -> h11.Request:
    """Reuse validated, immutable request headers for common envelope sizes

    Args:
        host: Telegram authority.
        path: Telegram request path.
        length: Envelope size in bytes.
    """
    import h11

    return h11.Request(
        method=b"POST",
        target=path,
        headers=[
            ("Host", host),
            ("Connection", "keep-alive"),
            ("Content-Type", "application/octet-stream"),
            ("Content-Length", str(length)),
        ],
    )


@dataclass(slots=True)
class _Connection:
    """One HTTP/1.1 stream, leased until the complete response is consumed

    Args:
        reader: Stream supplying HTTP response bytes.
        writer: Stream receiving outgoing HTTP requests.
        protocol: HTTP/1.1 state retained between keepalive cycles.
    """

    reader: asyncio.StreamReader
    writer: asyncio.StreamWriter
    protocol: h11.Connection

    async def write(self, host: str, path: str, payload: bytes) -> None:
        """Write one complete POST with no TCP transport header or padding

        Args:
            host: HTTP authority for the selected Telegram route.
            path: Telegram API request target.
            payload: One unframed MTProto envelope.
        """
        import h11

        request = _request(host, path, len(payload))
        send = self.protocol.send
        self.writer.writelines((send(request), send(h11.Data(data=payload)), send(h11.EndOfMessage())))
        await self.writer.drain()

    async def read(self, limit: int) -> bytes:
        """Consume exactly one response and enforce the limit even for chunked bodies

        Args:
            limit: Maximum accepted MTProto payload size in bytes.
        """
        import h11

        body = BytesIO()
        protocol = self.protocol
        # Some Telegram DCs put exactly two spaces before the HTTP/1.0 status code
        first = await self.reader.read(_READ_SIZE)
        if not first:
            raise TransportClosed("HTTP connection closed before a response")
        if len(first) < len(_TELEGRAM_STATUS_PREFIX) and _TELEGRAM_STATUS_PREFIX.startswith(first):
            first += await self.reader.readexactly(len(_TELEGRAM_STATUS_PREFIX) - len(first))
        telegram_status = first.startswith(_TELEGRAM_STATUS_PREFIX)
        protocol.receive_data(first.replace(_TELEGRAM_STATUS_PREFIX, b"HTTP/1.0 ", 1) if telegram_status else first)
        del first
        legacy_keepalive = False
        while True:
            event = protocol.next_event()
            if event is h11.NEED_DATA:
                protocol.receive_data(await self.reader.read(_READ_SIZE))
            elif isinstance(event, h11.Response):
                if not 200 <= event.status_code < 300:
                    # Telegram sends errors as HTTP status codes and requires ignoring the body
                    raise_transport_error_frame(event.status_code)
                headers = dict(event.headers)
                if b"content-length" in headers:
                    if b"transfer-encoding" in headers:
                        raise TransportError("ambiguous HTTP response framing")
                    if int(headers[b"content-length"]) > limit:
                        raise TransportError("HTTP response exceeds configured maximum")
                    if telegram_status and event.http_version == b"1.0":
                        # h11 disables persistence for HTTP/1.0, allow only explicitly delimited keepalive responses
                        connections = [v.lower() for k, v in event.headers if k == b"connection"]
                        legacy_keepalive = connections == [b"keep-alive"]
            elif isinstance(event, h11.Data):
                if body.tell() + len(event.data) > limit:
                    raise TransportError("HTTP response exceeds configured maximum")
                body.write(event.data)
            elif isinstance(event, h11.EndOfMessage):
                trailing, eof = protocol.trailing_data
                if trailing:
                    raise TransportError("unsolicited data after HTTP response")
                if eof or self.reader.at_eof():
                    self.writer.close()
                elif protocol.our_state is h11.DONE and protocol.their_state is h11.DONE:
                    protocol.start_next_cycle()
                elif legacy_keepalive:
                    self.protocol = h11.Connection(h11.CLIENT)
                else:
                    self.writer.close()
                return body.getvalue()
            elif not isinstance(event, h11.InformationalResponse):
                raise TransportClosed("HTTP connection closed before a complete response")


class _Session:
    """Own sockets, in-flight jobs and one bounded completion queue for a single connection generation"""

    def __init__(self) -> None:
        """Allocate socket permits lazily and reserve the last regular permit for the initial connection"""
        self.regular: asyncio.LifoQueue[_Connection | None] = asyncio.LifoQueue()
        self.poll: asyncio.LifoQueue[_Connection | None] = asyncio.LifoQueue()
        for _ in range(_POST_SOCKETS - 1):
            self.regular.put_nowait(None)
        self.poll.put_nowait(None)
        self.responses: asyncio.Queue[bytes | Exception] = asyncio.Queue(_POST_SOCKETS + 1)
        self.writers: set[asyncio.StreamWriter] = set()
        self.jobs: set[asyncio.Task[None]] = set()
        self.ready = False
        self.closed = False

    async def run(self, work: Coroutine[Any, Any, None], written: asyncio.Event | None = None) -> None:
        """Track an exchange through completion even when the caller only awaits its write

        Args:
            work: Connection setup or a single POST exchange.
            written: Optional early wakeup once a regular request has drained.
        """
        task = asyncio.create_task(work)
        self.jobs.add(task)
        task.add_done_callback(self.jobs.discard)
        try:
            if written is not None:
                task.add_done_callback(lambda _: written.set())
                await written.wait()
                if not task.done():
                    return
            await task
        except asyncio.CancelledError:
            caller = asyncio.current_task()
            if self.closed and (caller is None or not caller.cancelling()):
                raise TransportClosed("HTTP transport closed") from None
            if written is not None:
                task.cancel()
                await asyncio.gather(task, return_exceptions=True)
            raise

    async def close(self) -> None:
        """Detach all work and abort incomplete messages before another generation can use the transport"""
        self.closed = True
        self.regular.shutdown(immediate=True)
        self.poll.shutdown(immediate=True)
        self.responses.shutdown(immediate=True)
        caller = asyncio.current_task()
        jobs = [task for task in self.jobs if task is not caller]
        for task in jobs:
            task.cancel()
        for writer in self.writers:
            writer.transport.abort()
        if jobs:
            await asyncio.gather(*jobs, return_exceptions=True)


class HttpTransport:
    """Send raw MTProto envelopes through an independent pool of HTTP or HTTPS keepalive streams.

    A POST's response can carry any message for the session, including another request's reply. One receiver consumes all completed payloads. The sender supplies encrypted long polls separately.
    """

    def __init__(
        self, endpoint: ConnectionEndpoint, config: TransportConfig, *, connector: StreamConnector | None = None
    ) -> None:
        """Configure HTTP delivery without opening a socket or importing optional dependencies

        Args:
            endpoint: Telegram datacenter destination or explicit web address.
            config: HTTP or HTTPS selection, proxy, payload limit and I/O deadlines.
            connector: Optional custom TCP stream factory before TLS.
        """
        if config.protocol not in {"http", "https"}:
            raise ValueError("HttpTransport requires HTTP or HTTPS")
        self.endpoint = endpoint
        self.config = config
        self._connector = connector or default_stream_connector
        _, self._host, self._path = web_destination(endpoint, config.protocol)
        self._session: _Session | None = None
        self._connect_lock = asyncio.Lock()

    @property
    def is_connected(self) -> bool:
        """Whether the session can accept POSTs, opening replacement sockets as necessary"""
        return self._session is not None and self._session.ready

    async def connect(self) -> None:
        """Open the first regular socket, deferring additional connections until they are needed"""
        pending = self._session
        async with self._connect_lock:
            if pending is not None and pending.closed:
                raise TransportClosed("HTTP transport closed while connecting")
            if self.is_connected:
                return
            session = self._session = _Session()
            try:
                await session.run(self._initialize(session))
                if session.closed:
                    raise TransportClosed("HTTP transport closed while connecting")
                session.ready = True
            except BaseException:
                if self._session is session:
                    await self.close()
                raise

    async def _initialize(self, session: _Session) -> None:
        """Publish the first connected stream to waiting senders

        Args:
            session: Generation being connected.
        """
        session.regular.put_nowait(await self._open(session))

    async def _open(self, session: _Session) -> _Connection:
        """Open and register an HTTP socket with a fresh protocol parser

        Args:
            session: Generation that must close the stream on shutdown.
        """
        try:
            import h11
        except ImportError as exc:
            raise TransportError("HTTP and HTTPS require the miniproto[web] extra") from exc
        try:
            reader, writer = await open_web_stream(self.endpoint, self.config, self._connector)
        except TimeoutError as exc:
            raise TransportTimeout("HTTP connect timed out") from exc
        except TransportError:
            raise
        except (OSError, EOFError) as exc:
            raise TransportError("HTTP connect failed") from exc
        if session.closed:
            writer.transport.abort()
            raise TransportClosed("HTTP transport closed during connect")
        session.writers.add(writer)
        return _Connection(reader, writer, h11.Connection(h11.CLIENT))

    def _active(self) -> _Session:
        """Return the connected generation or fail before creating an exchange"""
        session = self._session
        if session is None or not session.ready:
            raise TransportClosed("HTTP transport is not connected")
        return session

    async def send(self, payload: bytes, *, quick_ack: bool = False) -> None:
        """Write a POST and leave its response to the session receiver

        Args:
            payload: One bounded unframed MTProto packet.
            quick_ack: Must be false because HTTP has no MTProto quick-ACK framing.
        """
        if quick_ack:
            raise TransportError("HTTP does not support quick acknowledgements")
        session = self._active()
        written = asyncio.Event()
        await session.run(self._post(session, payload, written), written)

    async def send_http_wait(self, payload: bytes) -> None:
        """Block on a dedicated long poll and deliver its response or failure through recv

        Args:
            payload: An encrypted envelope containing the sender's http_wait query.
        """
        session = self._active()
        await session.run(self._poll(session, payload))

    async def _poll(self, session: _Session, payload: bytes) -> None:
        """Publish poll errors in completion order before allowing the sender to stop polling

        Args:
            session: Generation receiving the poll result.
            payload: Complete encrypted long poll request.
        """
        try:
            await self._post(session, payload, None)
        except (TransportError, TransportFlood) as exc:
            if not session.closed:
                await session.responses.put(exc)
            raise

    async def _post(self, session: _Session, payload: bytes, written: asyncio.Event | None) -> None:
        """Reserve one socket through the end of its response, never pipelining requests

        Args:
            session: Generation owning the connection pool.
            payload: Complete request body.
            written: Signal a drained regular request, or None for a long poll.
        """
        import h11

        if not payload or len(payload) > self.config.max_payload_size:
            raise TransportError("HTTP payload is empty or exceeds configured maximum")
        pool = session.poll if written is None else session.regular
        if pool.empty():
            try:
                async with asyncio.timeout(self.config.write_timeout):
                    connection = await pool.get()
            except TimeoutError as exc:
                raise TransportTimeout("HTTP socket wait timed out") from exc
        else:
            connection = pool.get_nowait()
        reuse = False
        try:
            if connection is not None and (
                connection.reader.at_eof()
                or connection.reader.exception() is not None
                or connection.writer.is_closing()
            ):
                self._discard(session, connection)
                connection = None
            if connection is None:
                connection = await self._open(session)
            try:
                async with asyncio.timeout(self.config.write_timeout):
                    await connection.write(self._host, self._path, payload)
            except TimeoutError as exc:
                raise TransportTimeout("HTTP write timed out") from exc
            except (OSError, h11.ProtocolError) as exc:
                raise TransportError("HTTP write failed") from exc
            del payload
            if written is not None:
                written.set()
            try:
                async with asyncio.timeout(self.config.read_timeout):
                    data = await connection.read(self.config.max_payload_size)
            except (TransportError, TransportFlood):
                raise
            except TimeoutError as exc:
                raise TransportTimeout("HTTP read timed out") from exc
            except (OSError, EOFError, h11.ProtocolError) as exc:
                raise TransportError("invalid or incomplete HTTP response") from exc
            if data:
                await session.responses.put(data)
            reuse = not connection.writer.is_closing()
        except Exception as exc:
            # Only a successfully written regular POST no longer has a caller to receive its failure
            if written is None or not written.is_set():
                raise
            if not session.closed:
                await session.responses.put(exc)
        finally:
            if not reuse and connection is not None:
                self._discard(session, connection)
            if not session.closed:
                pool.put_nowait(connection if reuse else None)

    @staticmethod
    def _discard(session: _Session, connection: _Connection) -> None:
        """Drop a failed socket without repeating a potentially executed request

        Args:
            session: Generation tracking all live writers.
            connection: Failed or non-reusable HTTP stream.
        """
        session.writers.discard(connection.writer)
        connection.writer.transport.abort()

    async def recv(self) -> bytes:
        """Return the next nonempty response payload or raise the corresponding exchange failure"""
        session = self._active()
        try:
            result = await session.responses.get()
        except asyncio.QueueShutDown:
            raise TransportClosed("HTTP transport closed while receiving") from None
        if isinstance(result, Exception):
            raise result
        return result

    async def close(self) -> None:
        """Abort all sockets and wake blocked callers, discarding this generation's queued results"""
        session, self._session = self._session, None
        if session is not None:
            await session.close()
