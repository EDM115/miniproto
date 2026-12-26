"""Binary WS/WSS byte streams beneath Telegram transport framing and obfuscation.

The connector owns TCP, proxy and TLS setup. WebSocket message boundaries are independent of MTProto packet boundaries, so neither direction reassembles or sizes an MTProto packet here.
"""

from __future__ import annotations

import asyncio
from collections.abc import Buffer, Iterable
from typing import Any, cast

from miniproto.config import TransportConfig
from miniproto.connection.transport import StreamPair, TransportClosed, TransportError, TransportTimeout
from miniproto.errors import ProtocolValidationError

try:
    from h11 import ProtocolError as HTTPProtocolError
    from wsproto import ConnectionType, WSConnection
    from wsproto.connection import ConnectionState
    from wsproto.events import (
        AcceptConnection,
        BytesMessage,
        CloseConnection,
        Ping,
        RejectConnection,
        Request,
        TextMessage,
    )
    from wsproto.utilities import ProtocolError as WebSocketProtocolError
except ImportError:
    _AVAILABLE = False
else:
    _AVAILABLE = True

_MAX_UPGRADE_BYTES = 16 * 1024
_CHUNK_BYTES = 64 * 1024


async def upgrade_websocket(
    reader: asyncio.StreamReader, writer: asyncio.StreamWriter, *, host: str, path: str, config: TransportConfig
) -> StreamPair:
    """Upgrade an established TCP or TLS stream to Telegram's binary WebSocket transport

    Args:
        reader: Readable side of the connected socket or tunnel.
        writer: Writable side of the same stream. The caller closes it if the upgrade fails.
        host: WebSocket HTTP authority, including a non-default port if applicable.
        path: Telegram WebSocket request target, including the test suffix where applicable.
        config: Connection and write deadlines. The outer MTProto decoder enforces the application payload limit.

    Returns:
        An asyncio-compatible byte stream pair. Close and await the writer to release the receive task.

    Raises:
        TransportTimeout: If the opening handshake exceeds the connection deadline.
        TransportError: If the optional WebSocket dependency is unavailable or the upgrade fails.
    """
    if not _AVAILABLE:
        raise TransportError("WebSocket transport requires the 'web' extra, install miniproto[web]")
    connection = WSConnection(ConnectionType.CLIENT)
    try:
        async with asyncio.timeout(config.connect_timeout):
            writer.write(connection.send(Request(host=host, target=path, subprotocols=["binary"])))
            await writer.drain()
            header, trailing = await _read_upgrade(reader)
            connection.receive_data(header)
            event = next(connection.events(), None)
            if isinstance(event, RejectConnection):
                raise TransportError(f"WebSocket upgrade rejected with HTTP status {event.status_code}")
            if not isinstance(event, AcceptConnection) or event.subprotocol != "binary":
                raise TransportError("WebSocket upgrade did not negotiate the binary subprotocol")
    except TimeoutError as exc:
        raise TransportTimeout("WebSocket upgrade timed out") from exc
    except (HTTPProtocolError, WebSocketProtocolError, ValueError) as exc:
        raise TransportError("invalid WebSocket upgrade") from exc
    except TransportError:
        raise
    except OSError as exc:
        raise TransportError("WebSocket upgrade failed") from exc

    decoded = asyncio.StreamReader(limit=_CHUNK_BYTES)
    stream = _WebSocketStream(connection, reader, writer, decoded, trailing, config.write_timeout)
    return decoded, cast(asyncio.StreamWriter, stream)


async def _read_upgrade(reader: asyncio.StreamReader) -> tuple[bytes, bytes]:
    """Bound the opening headers independently of the stream limit and preserve any following frames

    Args:
        reader: Stream positioned at the HTTP response status line.
    """
    response = bytearray()
    while len(response) < _MAX_UPGRADE_BYTES:
        chunk = await reader.read(min(4096, _MAX_UPGRADE_BYTES - len(response)))
        if not chunk:
            raise TransportClosed("WebSocket closed during upgrade")
        search_from = max(0, len(response) - 3)
        response.extend(chunk)
        separator = response.find(b"\r\n\r\n", search_from)
        if separator < 0:
            continue
        header = bytes(response[: separator + 4])
        # wsproto validates the negotiated values, but retains only the last copy of repeated response fields
        names = [line.partition(b":")[0].lower() for line in header.split(b"\r\n")[1:]]
        if names.count(b"sec-websocket-accept") > 1 or names.count(b"sec-websocket-protocol") > 1:
            raise TransportError("duplicate WebSocket upgrade response header")
        return header, bytes(response[separator + 4 :])
    raise TransportError("WebSocket upgrade headers exceed the size limit")


class _WebSocketStream(asyncio.Transport):
    """Adapt one wsproto connection to the stream writer and reader flow-control interfaces"""

    def __init__(
        self,
        connection: WSConnection,
        source: asyncio.StreamReader,
        writer: asyncio.StreamWriter,
        decoded: asyncio.StreamReader,
        trailing: bytes,
        write_timeout: float,
    ) -> None:
        """Start the single reader that also answers controls while the application is idle

        Args:
            connection: Accepted WebSocket protocol state shared by both directions.
            source: Underlying TCP or TLS byte source.
            writer: Underlying TCP or TLS writer used for masked frames.
            decoded: Bounded reader receiving binary data in wire order.
            trailing: Bytes already read past the HTTP response headers.
            write_timeout: Maximum seconds allowed for backpressure or a closing handshake.
        """
        super().__init__()
        self._connection = connection
        self._writer = writer
        self._write_timeout = write_timeout
        self._closing = False
        self._close_timer: asyncio.TimerHandle | None = None
        self._readable = asyncio.Event()
        self._readable.set()
        self._decoded: asyncio.StreamReader | None = decoded
        decoded.set_transport(self)
        self._task = asyncio.create_task(self._receive(source, decoded, trailing), name="miniproto.websocket")

    @property
    def transport(self) -> asyncio.Transport:
        """Expose the adapter for stream backpressure, socket options and immediate aborts"""
        return self

    def get_extra_info(self, name: str, default: Any = None) -> Any:
        """Look up socket and TLS information on the underlying stream

        Args:
            name: Transport information key requested by the caller.
            default: Return value for unavailable information.
        """
        return self._writer.get_extra_info(name, default)

    def get_write_buffer_size(self) -> int:
        """Return the number of wire bytes still waiting to be written"""
        return self._writer.transport.get_write_buffer_size()

    def is_closing(self) -> bool:
        """Return whether the WebSocket or underlying stream has started closing"""
        return self._closing or self._writer.is_closing()

    def is_reading(self) -> bool:
        """Return whether the receive task can accept another network chunk"""
        return self._readable.is_set() and not self._closing

    def pause_reading(self) -> None:
        """Pause the receive task when the decoded stream reaches its high watermark"""
        self._readable.clear()

    def resume_reading(self) -> None:
        """Resume receiving when the decoded stream has room for another chunk"""
        self._readable.set()

    def write(self, data: Buffer) -> None:
        """Send a sequence of masked binary messages with bounded masking scratch space

        Args:
            data: Part of the obfuscated MTProto byte stream.
        """
        if self.is_closing():
            raise TransportClosed("WebSocket is closing")
        payload = bytes(data)
        for offset in range(0, len(payload), _CHUNK_BYTES):
            self._writer.write(self._connection.send(BytesMessage(data=payload[offset : offset + _CHUNK_BYTES])))

    def writelines(self, list_of_data: Iterable[Buffer]) -> None:
        """Write consecutive buffers in order without joining the payload and envelope

        Args:
            list_of_data: Buffers comprising a single ordered byte stream.
        """
        for data in list_of_data:
            self.write(data)

    async def drain(self) -> None:
        """Bound backpressure on both application data and automatic WebSocket control replies"""
        try:
            async with asyncio.timeout(self._write_timeout):
                await self._writer.drain()
        except TimeoutError as exc:
            error = TransportTimeout("WebSocket write timed out")
            if self._decoded is not None and self._decoded.exception() is None:
                self._decoded.set_exception(error)
            self.abort()
            raise error from exc

    def close(self) -> None:
        """Initiate a normal close and bound the wait for the peer's close frame"""
        if self._closing:
            return
        self._closing = True
        self.resume_reading()
        if self._writer.is_closing() or self._connection.state is not ConnectionState.OPEN:
            self.abort()
            return
        try:
            self._writer.write(self._connection.send(CloseConnection(code=1000)))
        except (OSError, WebSocketProtocolError):
            self.abort()
            return
        self._close_timer = asyncio.get_running_loop().call_later(self._write_timeout, self.abort)

    def abort(self) -> None:
        """Immediately terminate the underlying transport and release any blocked reader"""
        self._writer.transport.abort()
        self._finish()
        if self._task is not asyncio.current_task():
            self._task.cancel()

    def _finish(self) -> None:
        """Finish the readable stream once and cancel any outstanding close deadline"""
        self._closing = True
        if self._close_timer is not None:
            self._close_timer.cancel()
            self._close_timer = None
        if self._decoded is not None:
            self._decoded.feed_eof()
            self._decoded = None

    async def wait_closed(self) -> None:
        """Wait for the receive task and close the underlying stream within its write deadline"""
        await asyncio.gather(self._task, return_exceptions=True)
        try:
            async with asyncio.timeout(self._write_timeout):
                await self._writer.wait_closed()
        except TimeoutError:
            self.abort()

    async def _receive(self, source: asyncio.StreamReader, decoded: asyncio.StreamReader, trailing: bytes) -> None:
        """Forward binary fragments and handle WebSocket controls without exposing them as application bytes

        Args:
            source: Underlying socket reader.
            decoded: Flow-controlled byte stream consumed by the MTProto transport.
            trailing: Any initial WebSocket frames coalesced with the upgrade response.
        """
        connection = self._connection
        data = trailing
        try:
            while True:
                if not data:
                    await self._readable.wait()
                    data = await source.read(_CHUNK_BYTES)
                connection.receive_data(data or None)
                flush = False
                for event in connection.events():
                    if isinstance(event, BytesMessage):
                        if event.data and not self._closing:
                            decoded.feed_data(event.data)
                    elif isinstance(event, Ping) and connection.state is ConnectionState.OPEN:
                        self._writer.write(connection.send(event.response()))
                        flush = True
                    elif isinstance(event, TextMessage):
                        if connection.state is ConnectionState.OPEN:
                            self._writer.write(connection.send(CloseConnection(code=1003)))
                        raise ProtocolValidationError(
                            "transport_framing", context={"detail": "unexpected WebSocket text message"}
                        )
                    elif isinstance(event, CloseConnection):
                        if connection.state is ConnectionState.REMOTE_CLOSING:
                            self._closing = True
                            self._writer.write(connection.send(event.response()))
                            await self.drain()
                        elif connection.state is ConnectionState.OPEN:
                            # wsproto reports a malformed frame as a local close event
                            self._writer.write(connection.send(CloseConnection(code=event.code)))
                            raise ProtocolValidationError(
                                "transport_framing", context={"detail": "invalid WebSocket frame"}
                            )
                        return
                if not data:
                    return
                if flush:
                    await self.drain()
                data = b""
        except (OSError, ProtocolValidationError, WebSocketProtocolError) as exc:
            if decoded.exception() is None:
                decoded.set_exception(
                    exc
                    if isinstance(exc, OSError | ProtocolValidationError)
                    else TransportError("invalid WebSocket stream")
                )
        finally:
            self._finish()
            self._writer.close()
