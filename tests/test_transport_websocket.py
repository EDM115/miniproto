"""Offline WebSocket upgrade, framing, backpressure and close-handshake tests."""

from __future__ import annotations

import asyncio
import ssl
import struct
from collections.abc import AsyncGenerator, AsyncIterator
from contextlib import asynccontextmanager, suppress
from typing import TYPE_CHECKING

import pytest

from miniproto import event_loop
from miniproto.config import TransportConfig, TransportMode, TransportProtocol
from miniproto.connection import _web
from miniproto.connection.framing import PayloadFrame, PythonFrameCodec
from miniproto.connection.obfuscation import _stream
from miniproto.connection.tcp_intermediate import TcpIntermediateTransport
from miniproto.connection.transport import (
    ConnectionEndpoint,
    StreamPair,
    TransportClosed,
    TransportError,
    TransportTimeout,
    open_transport,
)
from miniproto.connection.websocket import upgrade_websocket
from miniproto.errors import ProtocolValidationError, TransportFlood

if TYPE_CHECKING:
    import wsproto
    from wsproto import events
else:
    wsproto = pytest.importorskip("wsproto")
    events = pytest.importorskip("wsproto.events")


@asynccontextmanager
async def _listener(
    context: ssl.SSLContext | None = None,
) -> AsyncGenerator[tuple[ConnectionEndpoint, asyncio.Future[StreamPair]]]:
    accepted: asyncio.Future[StreamPair] = asyncio.get_running_loop().create_future()

    def accept(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        accepted.set_result((reader, writer))

    async with asyncio.timeout(3), await asyncio.start_server(accept, "127.0.0.1", 0, ssl=context) as listener:
        try:
            yield ConnectionEndpoint(*listener.sockets[0].getsockname()[:2]), accepted
        finally:
            if accepted.done() and not accepted.cancelled():
                _, writer = accepted.result()
                writer.close()
                with suppress(OSError):
                    await writer.wait_closed()


@asynccontextmanager
async def _sockets() -> AsyncGenerator[tuple[StreamPair, StreamPair]]:
    async with _listener() as (endpoint, accepted):
        client = await asyncio.open_connection(endpoint.host, endpoint.port)
        try:
            yield client, await accepted
        finally:
            client[1].close()
            with suppress(OSError):
                await client[1].wait_closed()


async def _request(
    server: StreamPair, *, host: str = "venus.web.telegram.org", path: str = "/apiws_test"
) -> wsproto.WSConnection:
    peer = wsproto.WSConnection(wsproto.ConnectionType.SERVER)
    peer.receive_data(await server[0].readuntil(b"\r\n\r\n"))
    request = next(peer.events())
    assert isinstance(request, events.Request)
    assert request.host == host
    assert request.target == path
    assert request.subprotocols == ["binary"]
    assert not request.extensions
    return peer


async def _upgrade(
    client: StreamPair,
    server: StreamPair,
    *,
    config: TransportConfig | None = None,
    trailing: tuple[events.Event, ...] = (),
) -> tuple[StreamPair, wsproto.WSConnection]:
    pending = asyncio.create_task(
        upgrade_websocket(
            *client, host="venus.web.telegram.org", path="/apiws_test", config=config or TransportConfig(protocol="ws")
        )
    )
    peer = await _request(server)
    headers = peer.send(events.AcceptConnection(subprotocol="binary"))
    server[1].write(headers[:-2])
    await asyncio.sleep(0)
    server[1].write(headers[-2:] + b"".join(peer.send(event) for event in trailing))
    return await pending, peer


async def _events(peer: wsproto.WSConnection, server: StreamPair) -> AsyncIterator[events.Event]:
    while data := await server[0].read(65536):
        peer.receive_data(data)
        for event in peer.events():
            yield event


def test_binary_messages_are_one_duplex_stream_and_controls_work_without_a_pending_read() -> None:
    async def run() -> None:
        async with _sockets() as (client, server):
            incoming = (
                events.BytesMessage(data=b""),
                events.BytesMessage(data=b"be", message_finished=False),
                events.Ping(payload=b"keepalive"),
                events.Pong(payload=b"ignored"),
                events.BytesMessage(data=b"fore"),
                events.BytesMessage(data=b"after"),
            )
            (reader, writer), peer = await _upgrade(client, server, trailing=incoming)
            replies = _events(peer, server)
            assert await anext(replies) == events.Pong(payload=b"keepalive")
            assert await reader.readexactly(3) == b"bef"
            assert await reader.readexactly(8) == b"oreafter"
            payload = bytes(range(256)) * 2048
            writer.writelines([b"header", payload, b"suffix"])
            await writer.drain()
            received = bytearray()
            while len(received) < len(payload) + 12:
                event = await anext(replies)
                assert isinstance(event, events.BytesMessage)
                received.extend(event.data)
            assert received == b"header" + payload + b"suffix"
            writer.close()
            writer.close()
            close = await anext(replies)
            assert isinstance(close, events.CloseConnection) and close.code == 1000
            server[1].write(peer.send(close.response()))
            await writer.wait_closed()
            assert await reader.read() == b""
            with pytest.raises(TransportClosed):
                writer.write(b"closed")

    asyncio.run(run())


def test_server_close_preserves_final_mtproto_payload_and_error_in_the_same_read() -> None:
    async def run() -> None:
        async with _sockets() as (client, server):
            pair, peer = await _upgrade(client, server)

            async def connect(endpoint: ConnectionEndpoint, config: TransportConfig) -> StreamPair:
                return pair

            config = TransportConfig(mode="tcp_intermediate", max_payload_size=4)
            transport = TcpIntermediateTransport(
                ConnectionEndpoint("localhost", 443), config, connector=connect, server_side=True
            )
            await transport.connect()
            try:
                encoder = PythonFrameCodec(config.mode, max_payload_size=4)
                wire = encoder.encode_packet(b"data") + encoder.encode_packet(struct.pack("<i", -429))
                server[1].write(
                    peer.send(events.BytesMessage(data=wire[:2]))
                    + peer.send(events.BytesMessage(data=wire[2:]))
                    + peer.send(events.CloseConnection(code=1000, reason="  444  "))
                )
                close = await anext(_events(peer, server))
                assert isinstance(close, events.CloseConnection) and close.code == 1000
                await pair[1].wait_closed()
                assert await transport.recv() == b"data"
                with pytest.raises(TransportFlood):
                    await transport.recv()
                with pytest.raises(TransportClosed):
                    await transport.recv()
            finally:
                await transport.close()

    asyncio.run(run())


@pytest.mark.parametrize(
    "failure",
    [
        "status",
        "accept",
        "duplicate_accept",
        "duplicate_protocol",
        "missing",
        "unknown",
        "extension",
        "syntax",
        "large",
        "eof",
    ],
)
def test_opening_handshake_rejects_bad_or_incomplete_responses(failure: str) -> None:
    async def run() -> None:
        async with _sockets() as (client, server):
            pending = asyncio.create_task(
                upgrade_websocket(
                    *client, host="venus.web.telegram.org", path="/apiws_test", config=TransportConfig(protocol="ws")
                )
            )
            peer = await _request(server)
            response = peer.send(events.AcceptConnection(subprotocol=None if failure == "missing" else "binary"))
            if failure == "status":
                response = b"HTTP/1.1 403 untrusted-reason\r\nContent-Length: 0\r\n\r\n"
            elif failure == "accept":
                response = response.replace(b"Sec-WebSocket-Accept: ", b"Sec-WebSocket-Accept: bad")
            elif failure in {"duplicate_accept", "duplicate_protocol"}:
                field = b"sec-websocket-accept" if failure == "duplicate_accept" else b"sec-websocket-protocol"
                line = next(line for line in response.split(b"\r\n") if line.lower().startswith(field))
                response = response[:-2] + line + b"\r\n\r\n"
            elif failure == "unknown":
                response = response.replace(b"binary", b"untrusted-reason")
            elif failure == "extension":
                response = response[:-2] + b"Sec-WebSocket-Extensions: permessage-deflate\r\n\r\n"
            elif failure == "syntax":
                response = b"malformed HTTP response\r\n\r\n"
            elif failure == "large":
                response = b"HTTP/1.1 101 Switching Protocols\r\nX-Long: " + bytes(16384)
            elif failure == "eof":
                response = response[:-1]
            server[1].write(response)
            if failure == "eof":
                server[1].write_eof()
            with pytest.raises(TransportError, match="WebSocket") as raised:
                await pending
            assert "untrusted-reason" not in str(raised.value)
            if failure == "status":
                assert "403" in str(raised.value)

    asyncio.run(run())


@pytest.mark.parametrize(
    ("wire", "code"),
    [
        (b"\x81\x01x", 1003),
        (b"\x82\x80" + bytes(4), 1002),
        (b"\x09\x00", 1002),
        (b"\x88\x01x", 1002),
        (b"\x81\x01\xff", 1007),
    ],
)
def test_text_and_malformed_websocket_frames_fail_closed(wire: bytes, code: int) -> None:
    async def run() -> None:
        async with _sockets() as (client, server):
            (reader, writer), peer = await _upgrade(client, server)
            server[1].write(wire)
            with pytest.raises(ProtocolValidationError, match="WebSocket"):
                await reader.read(1)
            close = await anext(_events(peer, server))
            assert isinstance(close, events.CloseConnection) and close.code == code
            await writer.wait_closed()
            assert writer.is_closing()

    asyncio.run(run())


def test_truncated_frame_reports_only_the_bytes_that_arrived() -> None:
    async def run() -> None:
        async with _sockets() as (client, server):
            (reader, writer), _ = await _upgrade(client, server)
            server[1].write(b"\x82\x08abc")
            server[1].write_eof()
            with pytest.raises(asyncio.IncompleteReadError) as raised:
                await reader.readexactly(8)
            assert raised.value.partial == b"abc"
            await writer.wait_closed()
            assert writer.is_closing()

    asyncio.run(run())


def test_large_message_backpressures_and_resumes_without_a_message_sized_buffer(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    async def run() -> None:
        async with _sockets() as (client, server):
            config = TransportConfig(protocol="ws", max_payload_size=4)
            (reader, writer), peer = await _upgrade(client, server, config=config)
            flow = writer.transport
            assert isinstance(flow, asyncio.Transport)
            paused = asyncio.Event()
            pause = flow.pause_reading

            def pause_reading() -> None:
                pause()
                paused.set()

            monkeypatch.setattr(flow, "pause_reading", pause_reading)
            packet = b"\x01data"
            payload = packet * 100000
            server[1].write(peer.send(events.BytesMessage(data=payload)))
            await paused.wait()
            assert not flow.is_reading()
            assert await reader.readexactly(len(payload)) == payload
            assert flow.is_reading()
            writer.transport.abort()
            await writer.wait_closed()
            assert await reader.read() == b""

    asyncio.run(run())


def test_stalled_opening_handshake_times_out() -> None:
    async def run() -> None:
        async with _sockets() as (client, _):
            config = TransportConfig(protocol="ws", connect_timeout=0.02)
            with pytest.raises(TransportTimeout, match="upgrade"):
                await upgrade_websocket(*client, host="localhost", path="/apis", config=config)

    asyncio.run(run())


def test_unanswered_close_aborts_the_stream_and_unblocks_readers() -> None:
    async def run() -> None:
        async with _sockets() as (client, server):
            config = TransportConfig(protocol="ws", write_timeout=0.02)
            (reader, writer), peer = await _upgrade(client, server, config=config)
            pending = asyncio.create_task(reader.read(1))
            writer.close()
            frame = await anext(_events(peer, server))
            assert isinstance(frame, events.CloseConnection)
            await writer.wait_closed()
            assert await pending == b""
            assert client[1].is_closing()

    asyncio.run(run())


@pytest.mark.parametrize("control", [False, True])
def test_control_and_application_write_backpressure_have_deadlines(
    monkeypatch: pytest.MonkeyPatch, control: bool
) -> None:
    async def blocked() -> None:
        await asyncio.Future()

    async def run() -> None:
        async with _sockets() as (client, server):
            config = TransportConfig(protocol="ws", write_timeout=0.02)
            (reader, writer), peer = await _upgrade(client, server, config=config)
            monkeypatch.setattr(client[1], "drain", blocked)
            with pytest.raises(TransportTimeout, match="write"):
                if control:
                    server[1].write(peer.send(events.Ping(payload=b"still there")))
                    await reader.read(1)
                else:
                    writer.write(b"message")
                    await writer.drain()
            assert writer.is_closing()
            await writer.wait_closed()

    asyncio.run(run())


@pytest.mark.parametrize("protocol", ["ws", "wss"])
@pytest.mark.parametrize(
    ("mode", "tag"), [("tcp_abridged", 0xEF), ("tcp_intermediate", 0xEE), ("tcp_padded_intermediate", 0xDD)]
)
@pytest.mark.parametrize("optimized", [False, True])
def test_open_transport_exchanges_obfuscated_packets_over_binary_websocket(
    protocol: TransportProtocol,
    mode: TransportMode,
    tag: int,
    optimized: bool,
    request: pytest.FixtureRequest,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    context = None
    if protocol == "wss":
        context, trusted = request.getfixturevalue("proxy_tls_contexts")
        monkeypatch.setattr(_web, "_tls_context", lambda: trusted)

    async def run() -> None:
        packet = b"m" * (256 * 1024 + 72)
        config = TransportConfig(protocol=protocol, mode=mode, max_payload_size=len(packet), write_timeout=1)
        async with _listener(context) as (endpoint, accepted):
            opening = asyncio.create_task(open_transport(endpoint, config))
            server = await accepted
            assert (server[1].get_extra_info("ssl_object") is not None) == (protocol == "wss")
            peer = await _request(server, host=f"{endpoint.host}:{endpoint.port}", path="/apis")
            server[1].write(peer.send(events.AcceptConnection(subprotocol="binary")))
            transport = await opening
            replies = _events(peer, server)
            try:
                preamble = bytearray()
                while len(preamble) < 64:
                    event = await anext(replies)
                    assert isinstance(event, events.BytesMessage)
                    preamble.extend(event.data)
                assert len(preamble) == 64
                seed = bytes(preamble[8:56])
                decode = _stream(seed[:32], seed[32:])
                reverse = seed[::-1]
                encode = _stream(reverse[:32], reverse[32:])
                assert decode(bytes(preamble))[56:60] == bytes([tag]) * 4

                framing = PythonFrameCodec(mode, max_payload_size=len(packet), server_side=True)
                sending = asyncio.create_task(transport.send(packet, quick_ack=True))
                while True:
                    event = await anext(replies)
                    assert isinstance(event, events.BytesMessage)
                    decoded = framing.feed_data(decode(bytes(event.data)))
                    if decoded:
                        assert decoded == (PayloadFrame(packet, quick_ack_requested=True),)
                        break
                await sending
                reply = bytes(range(40))
                wire = encode(framing.encode_packet(reply) + framing.encode_packet(packet))
                server[1].write(
                    peer.send(events.BytesMessage(data=wire[:2], message_finished=False))
                    + peer.send(events.Ping(payload=b"keepalive"))
                    + peer.send(events.BytesMessage(data=wire[2:17]))
                    + peer.send(events.BytesMessage(data=wire[17:]))
                )
                assert await transport.recv() == reply
                assert await transport.recv() == packet
                assert await anext(replies) == events.Pong(payload=b"keepalive")
                closing = asyncio.create_task(transport.close())
                close = await anext(replies)
                assert isinstance(close, events.CloseConnection) and close.code == 1000
                server[1].write(peer.send(close.response()))
                await closing
            finally:
                await transport.close()

    if optimized:
        event_loop.run(run())
    else:
        asyncio.run(run())


def test_idle_control_frames_cannot_extend_the_mtproto_read_deadline() -> None:
    async def run() -> None:
        async with _listener() as (endpoint, accepted):
            config = TransportConfig(protocol="ws", read_timeout=0.05, write_timeout=0.1)
            opening = asyncio.create_task(open_transport(endpoint, config))
            server = await accepted
            peer = await _request(server, host=f"{endpoint.host}:{endpoint.port}", path="/apis")
            server[1].write(peer.send(events.AcceptConnection(subprotocol="binary")))
            transport = await opening
            try:
                reading = asyncio.create_task(transport.recv())
                while not reading.done():
                    server[1].write(peer.send(events.Ping(payload=b"ping")))
                    await asyncio.sleep(0.01)
                with pytest.raises(TransportTimeout, match="read"):
                    await reading
                assert not transport.is_connected
            finally:
                await transport.close()

    asyncio.run(run())


def test_cancelling_upgrade_terminates_partial_connection() -> None:
    async def run() -> None:
        async with _listener() as (endpoint, accepted):
            opening = asyncio.create_task(open_transport(endpoint, TransportConfig(protocol="ws")))
            server = await accepted
            await _request(server, host=f"{endpoint.host}:{endpoint.port}", path="/apis")
            opening.cancel()
            with pytest.raises(asyncio.CancelledError):
                await opening
            with suppress(ConnectionResetError):
                assert await server[0].read() == b""

    asyncio.run(run())


def test_cancelling_application_read_preserves_fragmented_binary_stream() -> None:
    async def run() -> None:
        async with _sockets() as (client, server):
            (reader, writer), peer = await _upgrade(client, server)
            try:
                pending = asyncio.create_task(reader.readexactly(8))
                server[1].write(
                    peer.send(events.BytesMessage(data=b"frag", message_finished=False))
                    + peer.send(events.Ping(payload=b"first"))
                )
                assert await anext(_events(peer, server)) == events.Pong(payload=b"first")
                pending.cancel()
                with pytest.raises(asyncio.CancelledError):
                    await pending
                server[1].write(peer.send(events.BytesMessage(data=b"ment")))
                assert await reader.readexactly(8) == b"fragment"
            finally:
                writer.transport.abort()
                await writer.wait_closed()

    asyncio.run(run())


@pytest.mark.parametrize("proxy_tls_contexts", ["mismatch"], indirect=True)
def test_wss_hostname_mismatch_prevents_upgrade(
    proxy_tls_contexts: tuple[ssl.SSLContext, ssl.SSLContext], monkeypatch: pytest.MonkeyPatch
) -> None:
    context, trusted = proxy_tls_contexts
    monkeypatch.setattr(_web, "_tls_context", lambda: trusted)

    async def run() -> None:
        async with _listener(context) as (endpoint, accepted):
            with pytest.raises(TransportError) as raised:
                await open_transport(endpoint, TransportConfig(protocol="wss"))
            assert isinstance(raised.value.__cause__, ssl.SSLCertVerificationError)
            assert not accepted.done()

    asyncio.run(run())
