"""Loopback HTTP peers for Telegram POST framing, concurrency, error and lifecycle tests."""

from __future__ import annotations

import asyncio
import ssl
import sys
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager, suppress

import pytest

from miniproto.auth.key_exchange import ReqPQMulti, ResPQ
from miniproto.config import TransportConfig
from miniproto.connection import _web
from miniproto.connection.http import _POST_SOCKETS, HttpTransport
from miniproto.connection.transport import (
    ConnectionEndpoint,
    StreamConnector,
    StreamPair,
    TransportClosed,
    TransportError,
    TransportTimeout,
    open_transport,
)
from miniproto.errors import TransportFlood
from miniproto.mtproto.codec import (
    HttpWait,
    MessageContainer,
    decode_encrypted_message,
    decode_message_body,
    decode_unencrypted_message,
    encode_encrypted_message,
    encode_unencrypted_message,
)


@asynccontextmanager
async def _peer(
    config: TransportConfig | None = None,
    *,
    connector: StreamConnector | None = None,
    tls: ssl.SSLContext | None = None,
) -> AsyncGenerator[tuple[HttpTransport, asyncio.Queue[StreamPair]]]:
    """Expose accepted sockets directly, leaving response timing under test control

    Args:
        config: HTTP transport settings for this client.
        connector: Optional stream opener to simulate a stalled or failing socket operation.
        tls: Optional server context for a real local TLS handshake.
    """
    peers: asyncio.Queue[StreamPair] = asyncio.Queue()
    writers: list[asyncio.StreamWriter] = []

    def accept(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        """Register one loopback peer for use and cleanup

        Args:
            reader: Server side of the request stream.
            writer: Server side of the response stream.
        """
        writers.append(writer)
        peers.put_nowait((reader, writer))

    async with asyncio.timeout(5), await asyncio.start_server(accept, "127.0.0.1", 0, ssl=tls) as server:
        endpoint = ConnectionEndpoint("127.0.0.1", server.sockets[0].getsockname()[1])
        transport = await open_transport(endpoint, config or TransportConfig(protocol="http"), connector=connector)
        try:
            assert isinstance(transport, HttpTransport)
            yield transport, peers
        finally:
            await transport.close()
            for writer in writers:
                writer.close()
            await asyncio.gather(*(writer.wait_closed() for writer in writers), return_exceptions=True)


async def _request(peer: StreamPair) -> bytes:
    """Check the wire request independently of the client's HTTP parser

    Args:
        peer: Server side of a connected HTTP stream.
    """
    reader, writer = peer
    lines = (await reader.readuntil(b"\r\n\r\n")).split(b"\r\n")
    assert lines[0] == b"POST /api HTTP/1.1"
    headers = dict(line.lower().split(b": ", 1) for line in lines[1:] if line)
    assert headers[b"host"] == f"127.0.0.1:{writer.get_extra_info('sockname')[1]}".encode()
    assert headers[b"connection"] == b"keep-alive"
    assert b"transfer-encoding" not in headers
    return await reader.readexactly(int(headers[b"content-length"]))


def _respond(peer: StreamPair, payload: bytes) -> None:
    """Send an ordinary length-delimited HTTP response

    Args:
        peer: Server side of the connected socket.
        payload: Response bytes to be delivered without MTProto TCP framing.
    """
    peer[1].write(b"HTTP/1.1 200 OK\r\nContent-Length: %d\r\n\r\n" % len(payload) + payload)


def test_http_handshake_uses_one_keepalive_socket_without_tcp_framing() -> None:
    """Exchange real unencrypted key-setup envelopes and handle fragmented, chunked and interim responses"""

    async def run() -> None:
        """Drive two sequential requests on the initial connection"""
        async with _peer(TransportConfig(protocol="http", mode="tcp_full")) as (transport, peers):
            await transport.connect()
            peer = await peers.get()
            for nonce in (1, 2):
                request = ReqPQMulti(nonce)
                await transport.send(encode_unencrypted_message(4 * nonce, request))
                packet = decode_unencrypted_message(await _request(peer))
                assert packet.msg_id == 4 * nonce and packet.body == request.serialize()
                response = ResPQ(nonce, 42, b"\x0f", (23,))
                body = encode_unencrypted_message(packet.msg_id + 1, response)
                for fragment in (
                    b"HTTP/1.1 100 Continue\r\n\r\nHTTP/1.",
                    b"1 200 OK\r\nTransfer-Encoding: chunked\r\n\r\n",
                    b"2\r\n" + body[:2] + b"\r\n",
                    b"%x\r\n" % (len(body) - 2) + body[2:] + b"\r",
                    b"\n0\r\n\r\n",
                ):
                    peer[1].write(fragment)
                    await asyncio.sleep(0)
                decoded = decode_unencrypted_message(await transport.recv())
                assert decoded.msg_id == packet.msg_id + 1
                assert ResPQ.deserialize(decoded.body) == response
            assert peers.empty()

    asyncio.run(run())


def test_http_wait_has_its_own_socket_and_shares_response_completion_order() -> None:
    """A pending long poll and an unanswered POST must not delay another RPC"""

    async def run() -> None:
        """Complete ordinary responses out of order around an encrypted empty poll container"""
        key = bytes(range(256))
        wait = HttpWait(0, 0, 1000)
        query = encode_encrypted_message(key, 1, 2, 4, 0, wait)
        empty = encode_encrypted_message(key, 1, 2, 5, 0, MessageContainer(()), client_to_server=False)
        async with _peer() as (transport, peers):
            await transport.send(b"first")
            first = await peers.get()
            assert await _request(first) == b"first"
            polling = asyncio.create_task(transport.send_http_wait(query))
            poll = await peers.get()
            assert (
                decode_message_body(decode_encrypted_message(key, await _request(poll), client_to_server=True).body)
                == wait
            )
            await transport.send(b"second")
            second = await peers.get()
            assert await _request(second) == b"second"
            _respond(second, b"early")
            assert await transport.recv() == b"early"
            assert not polling.done()
            _respond(poll, empty)
            assert await polling is None
            assert decode_message_body(decode_encrypted_message(key, await transport.recv()).body) == MessageContainer(
                ()
            )
            polling = asyncio.create_task(transport.send_http_wait(query))
            assert await _request(poll) == query
            _respond(poll, b"")
            await polling
            _respond(first, b"late")
            assert await transport.recv() == b"late"
            assert peers.empty()

    asyncio.run(run())


def test_http_concurrency_is_bounded_and_polls_still_progress() -> None:
    """Use every regular socket, confirm backpressure and reuse a freed socket without pipelining"""

    async def run() -> None:
        """Block a queued write until a regular POST finishes"""
        async with _peer() as (transport, peers):
            sockets = []
            for index in range(_POST_SOCKETS):
                await transport.send(bytes([index]))
                peer = await peers.get()
                sockets.append(peer)
                assert await _request(peer) == bytes([index])
            blocked = asyncio.create_task(transport.send(b"waiting"))
            polling = asyncio.create_task(transport.send_http_wait(b"poll"))
            poll = await peers.get()
            assert await _request(poll) == b"poll"
            _respond(poll, b"awake")
            await polling
            assert await transport.recv() == b"awake"
            assert not blocked.done() and peers.empty()
            _respond(sockets[0], b"done")
            assert await transport.recv() == b"done"
            await blocked
            assert await _request(sockets[0]) == b"waiting"
            assert peers.empty()

    asyncio.run(run())


@pytest.mark.parametrize("poll", [False, True])
@pytest.mark.parametrize("status", [302, 404, 429, 444, 503])
def test_http_status_is_a_transport_error_and_the_body_is_ignored(status: int, poll: bool) -> None:
    """Report each HTTP failure once, before reading any potentially large error body

    Args:
        status: Telegram transport or intermediary HTTP status code.
        poll: Whether this response failed on the dedicated socket.
    """

    async def run() -> None:
        """Check delivery to the consumer and reuse of the remaining session"""
        async with _peer(TransportConfig(protocol="http", max_payload_size=8)) as (transport, peers):
            regular = await peers.get()
            if poll:
                waiter = asyncio.create_task(transport.send_http_wait(b"test"))
                failed = await peers.get()
            else:
                waiter = None
                await transport.send(b"test")
                failed = regular
            assert await _request(failed) == b"test"
            failed[1].write(b"HTTP/1.1 %d Error\r\nContent-Length: 10000000\r\n\r\npartial" % status)
            kind = TransportFlood if status == 429 else TransportError
            with pytest.raises(kind) as received:
                await transport.recv()
            assert received.value.code == status
            if waiter is not None:
                with pytest.raises(kind) as raised:
                    await waiter
                assert raised.value is received.value
            assert await failed[0].read() == b""
            await transport.send(b"next")
            healthy = regular if poll else await peers.get()
            assert await _request(healthy) == b"next"
            _respond(healthy, b"complete")
            assert await transport.recv() == b"complete"

    asyncio.run(run())


@pytest.mark.parametrize(
    ("response", "error"),
    [
        (b"HTTP/1.1 200 OK\r\nContent-Length: 9\r\n\r\n", "exceeds"),
        (b"HTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\n\r\n4\r\n1234\r\n5\r\n56789\r\n", "exceeds"),
        (b"HTTP/1.1 200 OK\r\nContent-Length: 5\r\nContent-Length: 7\r\n\r\n", "invalid"),
        (b"HTTP/1.1 200 OK\r\nContent-Length: 5\r\nTransfer-Encoding: chunked\r\n\r\n", "ambiguous"),
        (b"HTTP/1.1 200 OK\r\nContent-Length: 4\r\n\r\nxx", "incomplete"),
        (b"not an HTTP response\r\n\r\n", "invalid"),
        (b"HTTP/1.1 200 OK\r\nContent-Length: 1\r\n\r\nxHTTP/1.1 204 No Content\r\n\r\n", "unsolicited"),
    ],
)
def test_http_rejects_bad_or_oversized_responses(response: bytes, error: str) -> None:
    """Enforce bounded complete responses and never recycle a broken stream

    Args:
        response: Raw HTTP response bytes from the local peer.
        error: Expected failure category.
    """

    async def run() -> None:
        """Exercise malformed HTTP with no dependency on Telegram"""
        async with _peer(TransportConfig(protocol="http", max_payload_size=8)) as (transport, peers):
            await transport.send(b"request")
            peer = await peers.get()
            await _request(peer)
            peer[1].write(response)
            if error == "incomplete":
                peer[1].write_eof()
            with pytest.raises(TransportError, match=error):
                await transport.recv()
            assert await peer[0].read() == b""

    asyncio.run(run())


def test_http_rejects_outbound_limits_and_quick_ack_without_writing() -> None:
    """Local validation failures preserve the connected stream for a packet exactly at the limit"""

    async def run() -> None:
        """Verify no bytes from rejected sends precede the accepted request"""
        async with _peer(TransportConfig(protocol="http", max_payload_size=4)) as (transport, peers):
            peer = await peers.get()
            with pytest.raises(TransportError, match="quick"):
                await transport.send(b"data", quick_ack=True)
            for invalid in (b"", b"large"):
                with pytest.raises(TransportError, match="maximum"):
                    await transport.send(invalid)
            await transport.send(b"data")
            assert await _request(peer) == b"data"
            # Only the HTTP status carries errors, four payload bytes are ordinary data
            payload = (-429).to_bytes(4, "little", signed=True)
            _respond(peer, payload)
            assert await transport.recv() == payload

    asyncio.run(run())


def test_http_connection_close_or_eof_reopens_for_the_next_request() -> None:
    """Server-requested closure and EOF-delimited responses each retire a socket without replay"""

    async def run() -> None:
        """Verify a fresh socket is usable immediately after the previous reply"""
        async with _peer() as (transport, peers):
            for headers in (b"Content-Length: 4\r\nConnection: close\r\n", b""):
                await transport.send(b"post")
                peer = await peers.get()
                assert await _request(peer) == b"post"
                peer[1].write(b"HTTP/1.1 200 OK\r\n" + headers + b"\r\ndone")
                if not headers:
                    peer[1].write_eof()
                assert await transport.recv() == b"done"
                assert await peer[0].read() == b""

    asyncio.run(run())


def test_http_read_and_socket_acquisition_deadlines() -> None:
    """Time out saturated pools and stalled response bodies independently"""

    async def run() -> None:
        """Hold every regular response incomplete"""
        async with _peer(TransportConfig(protocol="http", read_timeout=0.25, write_timeout=0.03)) as (transport, peers):
            for _ in range(_POST_SOCKETS):
                await transport.send(b"post")
                peer = await peers.get()
                await _request(peer)
                peer[1].write(b"HTTP/1.1 200 OK\r\nContent-Length: 5\r\n\r\nx")
            with pytest.raises(TransportTimeout, match="socket wait"):
                await transport.send(b"blocked")
            with pytest.raises(TransportTimeout, match="read"):
                await transport.recv()

    asyncio.run(run())


def test_http_connect_timeout_cancellation_and_missing_dependency(monkeypatch: pytest.MonkeyPatch) -> None:
    """Never leave a partial session after setup failure or concurrent close

    Args:
        monkeypatch: Simulate an installation without the optional web dependencies.
    """

    async def run() -> None:
        """Block socket creation without touching any external network"""
        started = asyncio.Event()

        async def stall(endpoint: ConnectionEndpoint, config: TransportConfig) -> StreamPair:
            """Simulate a pending TCP connection

            Args:
                endpoint: Unused loopback target.
                config: Unused connection settings.
            """
            started.set()
            await asyncio.Event().wait()
            raise AssertionError("unreachable")

        endpoint = ConnectionEndpoint("127.0.0.1", 80)
        transport = HttpTransport(endpoint, TransportConfig(protocol="http", connect_timeout=0.03), connector=stall)
        with pytest.raises(TransportTimeout, match="connect"):
            await transport.connect()
        assert not transport.is_connected
        started.clear()
        connecting = asyncio.create_task(transport.connect())
        await started.wait()
        concurrent = asyncio.create_task(transport.connect())
        await asyncio.sleep(0)
        await transport.close()
        for attempt in (connecting, concurrent):
            with pytest.raises(TransportClosed):
                await attempt
        assert not transport.is_connected
        monkeypatch.setitem(sys.modules, "h11", None)
        with pytest.raises(TransportError, match=r"miniproto\[web\]"):
            await transport.connect()
        assert not transport.is_connected

    asyncio.run(run())


@pytest.mark.parametrize("action", ["timeout", "cancel", "close"])
def test_http_interrupted_writes_retire_the_affected_stream(monkeypatch: pytest.MonkeyPatch, action: str) -> None:
    """Simulate persistent stream backpressure and recover on a new socket

    Args:
        monkeypatch: Replace the first client writer's drain operation.
        action: Fail the write by deadline, caller cancellation or transport shutdown.
    """

    async def run() -> None:
        """Withhold completion of the first drain"""
        first = True

        async def connector(endpoint: ConnectionEndpoint, config: TransportConfig) -> StreamPair:
            """Stall only the first loopback writer

            Args:
                endpoint: Actual local peer address.
                config: Transport settings passed through by the HTTP opener.
            """
            nonlocal first
            reader, writer = await asyncio.open_connection(endpoint.host, endpoint.port)
            if first:
                monkeypatch.setattr(writer, "drain", asyncio.Event().wait)
                first = False
            return reader, writer

        timeout = 0.03 if action == "timeout" else 3.0
        async with _peer(TransportConfig(protocol="http", write_timeout=timeout), connector=connector) as (
            transport,
            peers,
        ):
            sending = asyncio.create_task(transport.send(b"first"))
            failed = await peers.get()
            assert await _request(failed) == b"first"
            if action == "cancel":
                sending.cancel()
                with pytest.raises(asyncio.CancelledError):
                    await sending
            elif action == "close":
                await transport.close()
                with pytest.raises(TransportClosed):
                    await sending
                await transport.connect()
            else:
                with pytest.raises(TransportTimeout, match="write"):
                    await sending
            assert await failed[0].read() == b""
            await transport.send(b"second")
            second = await peers.get()
            assert await _request(second) == b"second"
            _respond(second, b"ok")
            assert await transport.recv() == b"ok"

    asyncio.run(run())


@pytest.mark.parametrize("opening", [True, False])
def test_cancelling_http_wait_does_not_cancel_regular_requests(opening: bool) -> None:
    """Release the poll permit and discard incomplete poll results on cancellation

    Args:
        opening: Cancel while opening the socket or during a response body.
    """

    async def run() -> None:
        """Cancel and replace a long poll while a regular POST remains in progress"""
        attempts = 0
        started = asyncio.Event()

        async def connector(endpoint: ConnectionEndpoint, config: TransportConfig) -> StreamPair:
            """Optionally pause before establishing the second socket

            Args:
                endpoint: Actual loopback address.
                config: Transport settings from the HTTP opener.
            """
            nonlocal attempts
            attempts += 1
            if opening and attempts == 2:
                started.set()
                await asyncio.Event().wait()
            return await asyncio.open_connection(endpoint.host, endpoint.port)

        async with _peer(connector=connector) as (transport, peers):
            regular = await peers.get()
            await transport.send(b"regular")
            assert await _request(regular) == b"regular"
            poll = asyncio.create_task(transport.send_http_wait(b"old"))
            old = None
            if opening:
                await started.wait()
            else:
                old = await peers.get()
                assert await _request(old) == b"old"
                old[1].write(b"HTTP/1.1 200 OK\r\nContent-Length: 5\r\n\r\nx")
            poll.cancel()
            with pytest.raises(asyncio.CancelledError):
                await poll
            if old is not None:
                with suppress(ConnectionResetError):
                    assert await old[0].read() == b""
            _respond(regular, b"healthy")
            assert await transport.recv() == b"healthy"
            replacement = asyncio.create_task(transport.send_http_wait(b"new"))
            current = await peers.get()
            assert await _request(current) == b"new"
            _respond(current, b"current")
            await replacement
            assert await transport.recv() == b"current"

    asyncio.run(run())


def test_http_close_wakes_pending_read_poll_and_sender_and_reconnect_is_clean() -> None:
    """Shut down all active and waiting streams without leaking any completion into the next generation"""

    async def run() -> None:
        """Reconnect the exact transport object after interrupting a saturated session"""
        async with _peer() as (transport, peers):
            for _ in range(_POST_SOCKETS):
                await transport.send(b"pending")
                await _request(await peers.get())
            waiting = asyncio.create_task(transport.send(b"queued"))
            receiving = asyncio.create_task(transport.recv())
            polling = asyncio.create_task(transport.send_http_wait(b"poll"))
            poll = await peers.get()
            assert await _request(poll) == b"poll"
            await transport.close()
            await transport.close()
            assert not transport.is_connected
            for waiter in (waiting, receiving, polling):
                with pytest.raises(TransportClosed):
                    await waiter
            with pytest.raises(TransportClosed):
                await transport.recv()
            with pytest.raises(TransportClosed):
                await transport.send(b"disconnected")
            await transport.connect()
            await transport.send(b"new")
            new = await peers.get()
            assert await _request(new) == b"new"
            _respond(new, b"fresh")
            assert await transport.recv() == b"fresh"

    asyncio.run(run())


def test_https_uses_verified_tls_before_sending_mtproto(
    monkeypatch: pytest.MonkeyPatch, proxy_tls_contexts: tuple[ssl.SSLContext, ssl.SSLContext]
) -> None:
    """Exchange a real HTTPS request with a trusted local server and hostname verification

    Args:
        monkeypatch: Replace system trust with an ephemeral loopback test authority.
        proxy_tls_contexts: Local server context and client context trusting its issuer.
    """

    async def run() -> None:
        """Require TLS and exercise the same HTTP keepalive path"""
        server_tls, client_tls = proxy_tls_contexts
        monkeypatch.setattr(_web, "_tls_context", lambda: client_tls)
        async with _peer(TransportConfig(protocol="https"), tls=server_tls) as (transport, peers):
            peer = await peers.get()
            assert peer[1].get_extra_info("ssl_object") is not None
            await transport.send(b"encrypted")
            assert await _request(peer) == b"encrypted"
            _respond(peer, b"ok")
            assert await transport.recv() == b"ok"

    asyncio.run(run())


def test_http_telegram_status_line_preserves_explicit_legacy_keepalive() -> None:
    """Tolerate Telegram's split HTTP/1.0 status prefix while preserving the original headers and body"""

    async def run() -> None:
        """Reuse only requests explicitly delimited for persistence, then deliver a transport error"""
        async with _peer() as (transport, peers):
            peer = await peers.get()
            for split in range(1, 12):
                await transport.send(b"post")
                assert await _request(peer) == b"post"
                body = b"HTTP/1.0  200 OK\r\n"
                response = b"HTTP/1.0  200 OK\r\nConnection: Keep-Alive\r\nContent-Length: %d\r\n\r\n" % len(body)
                for fragment in (response[:split], response[split:], body[:5], body[5:]):
                    peer[1].write(fragment)
                    await asyncio.sleep(0)
                assert await transport.recv() == body
            await transport.send(b"last")
            assert await _request(peer) == b"last"
            peer[1].write(b"HTTP/1.0  429 Too Many Requests\r\nContent-Length: 42\r\n\r\n")
            with pytest.raises(TransportFlood):
                await transport.recv()
            assert peers.empty()

    asyncio.run(run())


@pytest.mark.parametrize("line", [b"HTTP/1.1  200 OK", b" HTTP/1.0  200 OK", b"HTTP/1.0   200 OK", b"HTTP/1.0  2xx OK"])
def test_http_status_compatibility_does_not_relax_other_status_lines(line: bytes) -> None:
    """Keep strict response parsing outside the observed Telegram prefix

    Args:
        line: An invalid status line that must still fail through h11.
    """

    async def run() -> None:
        """Reject an invalid response without publishing its body"""
        async with _peer() as (transport, peers):
            await transport.send(b"post")
            peer = await peers.get()
            await _request(peer)
            peer[1].write(line + b"\r\nContent-Length: 4\r\n\r\nbody")
            with pytest.raises(TransportError, match="invalid"):
                await transport.recv()

    asyncio.run(run())


def test_http_poll_failures_before_reading_wake_the_receiver_once() -> None:
    """Deliver validation and connector failures to both the poller and the shared receiver"""

    async def run() -> None:
        """Recover the same dedicated permit after each failed attempt"""
        attempts = 0

        async def connector(endpoint: ConnectionEndpoint, config: TransportConfig) -> StreamPair:
            """Fail only the first attempt to open the polling socket

            Args:
                endpoint: Loopback API address.
                config: Forwarded transport settings.
            """
            nonlocal attempts
            attempts += 1
            if attempts == 2:
                raise ConnectionRefusedError
            return await asyncio.open_connection(endpoint.host, endpoint.port)

        async with _peer(TransportConfig(protocol="http", max_payload_size=4), connector=connector) as (
            transport,
            peers,
        ):
            await peers.get()
            for query, error in ((b"too long", "maximum"), (b"next", "connect")):
                with pytest.raises(TransportError, match=error) as sent:
                    await transport.send_http_wait(query)
                with pytest.raises(TransportError) as received:
                    await transport.recv()
                assert sent.value is received.value
            waiting = asyncio.create_task(transport.send_http_wait(b"last"))
            poll = await peers.get()
            assert await _request(poll) == b"last"
            _respond(poll, b"good")
            await waiting
            assert await transport.recv() == b"good"

    asyncio.run(run())


@pytest.mark.parametrize("error", [False, True])
def test_http_close_interrupts_response_backpressure_and_discards_queued_results(error: bool) -> None:
    """A missing consumer must not leave the poller alive or leak queued packets on reconnect

    Args:
        error: Use either a successful packet or a transport error for the blocked delivery.
    """

    async def run() -> None:
        """Block a poll on a full result queue, close, then reconnect"""
        async with _peer() as (transport, peers):
            await peers.get()
            poll = None
            for _ in range(_POST_SOCKETS + 1):
                waiting = asyncio.create_task(transport.send_http_wait(b"wait"))
                if poll is None:
                    poll = await peers.get()
                assert await _request(poll) == b"wait"
                _respond(poll, b"stale")
                await waiting
            assert poll is not None
            waiting = asyncio.create_task(transport.send_http_wait(b"wait"))
            assert await _request(poll) == b"wait"
            if error:
                poll[1].write(b"HTTP/1.1 404 Error\r\nContent-Length: 0\r\n\r\n")
                assert await poll[0].read() == b""
            else:
                _respond(poll, b"overflow")
            await transport.send(b"post")
            assert not waiting.done()
            await transport.close()
            with pytest.raises(TransportClosed):
                await waiting
            await transport.connect()
            await transport.send(b"new")
            current = await peers.get()
            assert await _request(current) == b"new"
            _respond(current, b"fresh")
            assert await transport.recv() == b"fresh"

    asyncio.run(run())


def test_http_large_response_is_bounded_across_many_reads() -> None:
    """An exactly permitted large packet can span arbitrary HTTP read fragments"""

    async def run() -> None:
        """Echo a large immutable body without a separate transport codec"""
        packet = bytes(range(256)) * 2048
        async with _peer(TransportConfig(protocol="http", max_payload_size=len(packet))) as (transport, peers):
            posting = asyncio.create_task(transport.send(packet))
            peer = await peers.get()
            assert await _request(peer) == packet
            await posting
            _respond(peer, packet)
            assert await transport.recv() == packet

    asyncio.run(run())


@pytest.mark.parametrize("proxy_tls_contexts", ["mismatch"], indirect=True)
def test_https_rejects_mismatched_hostnames(
    monkeypatch: pytest.MonkeyPatch, proxy_tls_contexts: tuple[ssl.SSLContext, ssl.SSLContext]
) -> None:
    """A trusted certificate for another address must still fail before any POST

    Args:
        monkeypatch: Supply only the loopback test authority to the HTTP client.
        proxy_tls_contexts: TLS server with a mismatched identity and a client trusting its issuer.
    """

    async def run() -> None:
        """Check hostname verification and the public transport error"""
        server_tls, client_tls = proxy_tls_contexts
        monkeypatch.setattr(_web, "_tls_context", lambda: client_tls)
        with pytest.raises(TransportError) as failed:
            async with _peer(TransportConfig(protocol="https"), tls=server_tls):
                pytest.fail("HTTPS accepted the wrong hostname")
        assert isinstance(failed.value.__cause__, ssl.SSLCertVerificationError)

    asyncio.run(run())
