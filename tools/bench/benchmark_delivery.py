"""Measure warm Client delivery over encrypted TCP intermediate loopback.

Push latency starts with a complete framed packet and ends on entry to the last public NewMessage callback. History latency includes the client call, loopback request and encrypted reply, peer observation and construction of every public Message. No live credentials or external endpoints are used.
"""

from __future__ import annotations

import argparse
import asyncio
import gc
import json
import os
import time
import tracemalloc
from collections.abc import Mapping, Sequence
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from miniproto import (
    AuthKey,
    Client,
    ClientConfig,
    DCOption,
    InMemorySessionStorage,
    Message,
    NewMessage,
    PeerCacheEntry,
    SessionRecord,
    TransportConfig,
    UserIdentity,
    event_loop,
)
from miniproto.connection.framing import create_frame_codec, native_transport_available
from miniproto.crypto.native import native_available
from miniproto.invoke import _innermost_request
from miniproto.mtproto.codec import DecodedEncryptedMessage, RpcResult, encode_encrypted_message
from miniproto.raw import functions, types
from miniproto.session.models import session_record_from_mapping
from miniproto.tl.codec import decode_object
from miniproto.tl.fast import native_fast_paths_available
from tools.bench.fake_mtproto import FakeMTProtoServer, benchmark_service_reply
from tools.bench.reporting import build_benchmark_report, sample_statistics, write_benchmark_report

_DATE = 1_800_000_000
_ACCESS_HASH = 123456


def parse_args(argv: Sequence[str] | None = None, env: Mapping[str, str] | None = None) -> argparse.Namespace:
    """Select synthetic session sizes, payload widths and sampling depth.

    Args:
        argv: CLI tokens, or None to read the process command line.
        env: Benchmark defaults, or None to read the process environment.
    """
    values = os.environ if env is None else env
    parser = argparse.ArgumentParser(description="Measure encrypted loopback delivery to public Client consumers")
    parser.add_argument(
        "--mode",
        choices=("smoke", "full"),
        default=values.get("MINIPROTO_BENCH_MODE", "smoke"),
        help="choose small smoke or larger full workload defaults",
    )
    parser.add_argument(
        "--runs",
        type=int,
        default=values.get("MINIPROTO_BENCH_RUNS") or None,
        help="timed samples per case, default 5 in smoke mode or 100 in full mode",
    )
    parser.add_argument(
        "--peers", nargs="+", type=int, help="saved peer counts, default 1 in smoke mode or 1 and 10000 in full mode"
    )
    parser.add_argument(
        "--widths",
        nargs="+",
        type=int,
        help="messages per pushed envelope, default 1 in smoke mode or 1 and 16 in full mode",
    )
    parser.add_argument(
        "--pages",
        nargs="+",
        type=int,
        help="messages per history page, default 1 and 10 in smoke mode or 1, 10 and 100 in full mode",
    )
    parser.add_argument(
        "--memory",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="trace one separate operation per case, enabled by default",
    )
    parser.add_argument(
        "--json",
        type=Path,
        default=values.get("MINIPROTO_BENCH_JSON") or None,
        help="optional JSON report file, default MINIPROTO_BENCH_JSON",
    )
    args = parser.parse_args(argv)
    smoke = args.mode == "smoke"
    if args.runs is None:
        args.runs = 5 if smoke else 100
    args.peers = args.peers or ([1] if smoke else [1, 10_000])
    args.widths = args.widths or ([1] if smoke else [1, 16])
    args.pages = args.pages or ([1, 10] if smoke else [1, 10, 100])
    if min(args.runs, *args.peers, *args.widths, *args.pages) < 1:
        parser.error("--runs, --peers, --widths and --pages must be positive")
    return args


class _DeliveryServer(FakeMTProtoServer):
    """Serve the initial cursor and prepared history replies, and allow unsolicited pushes on the same connection."""

    def __init__(self, peers: int) -> None:
        """Create a synthetic sender shared by update and history fixtures.

        Args:
            peers: Number of cached user identities in the client.
        """
        super().__init__(bytes(range(256)), TransportConfig(mode="tcp_intermediate"), self._respond)
        self.codec = create_frame_codec(
            self.config.mode, max_payload_size=self.config.max_payload_size, server_side=True
        )
        self.writer: asyncio.StreamWriter | None = None
        self.user = types.User(
            id=(peers + 1) // 2, access_hash=_ACCESS_HASH, first_name="Ada", username="delivery_user"
        )
        self.pages: dict[tuple[int, int], bytes] = {}
        self.history_requests = 0
        self.initialized = False

    async def _handle_client(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        """Capture the outbound stream while the existing fake handles all requests and acknowledgments.

        Args:
            reader: Inbound loopback stream.
            writer: Outbound loopback stream shared with the push source.
        """
        self.writer = writer
        await super()._handle_client(reader, writer)

    def _respond(self, message: DecodedEncryptedMessage) -> object | None:
        """Validate every request against the expected synthetic login or history page.

        Args:
            message: Decrypted request leaf from the loopback client.
        """
        if message.seq_no % 2 == 0:
            return benchmark_service_reply(message)
        request, end = decode_object(message.body)
        if end != len(message.body):
            raise RuntimeError("unexpected trailing request data")
        request = _innermost_request(request)
        if isinstance(request, functions.UpdatesGetState) and not self.initialized:
            self.initialized = True
            self.session_id = message.session_id
            return RpcResult(message.msg_id, types.UpdatesState(pts=1, qts=0, seq=1, date=_DATE, unread_count=0))
        if isinstance(request, functions.MessagesGetHistory) and self.initialized:
            if request.peer != types.InputPeerUser(user_id=self.user.id, access_hash=_ACCESS_HASH):
                raise RuntimeError("history resolved the wrong saved peer")
            self.history_requests += 1
            return RpcResult(message.msg_id, self.pages[request.offset_id, request.limit])
        raise RuntimeError(f"unexpected loopback request {type(request).__name__}")

    def frame(self, body: bytes) -> bytes:
        """Prepare a fresh encrypted server packet before timing the push.

        Args:
            body: Serialized updates envelope for this operation.
        """
        state = self._state
        if state is None or not self.initialized:
            raise RuntimeError("missing loopback state")
        packet = encode_encrypted_message(
            self.auth_key,
            self.server_salt,
            self.session_id,
            state.next_msg_id() | 3,
            state.next_seq_no(content_related=True),
            body,
            client_to_server=False,
        )
        return self.codec.encode_packet(packet)

    def prepare_history(self, width: int) -> dict[int, tuple[types.Message, ...]]:
        """Pre-serialize two distinct pages for alternating requests to detect stale results.

        Args:
            width: Number of messages returned by each history request.
        """
        history = {}
        for offset in (width + 1, 2 * width + 1):
            page = _messages(self.user, range(offset - 1, offset - width - 1, -1))
            history[offset] = page
            self.pages[offset, width] = types.MessagesMessages(
                messages=page, topics=(), chats=(), users=(self.user,)
            ).serialize()
        return history


def _storage(server: _DeliveryServer, peers: int) -> InMemorySessionStorage:
    """Seed an authorized in-memory session with one pinned loopback route and a cold sender profile.

    Args:
        server: Bound loopback server whose test key and endpoint are used.
        peers: Exact number of preexisting user identities.
    """
    entries = tuple(
        PeerCacheEntry(id=i, kind="user", access_hash=_ACCESS_HASH if i == server.user.id else i + 100)
        for i in range(1, peers + 1)
    )
    return InMemorySessionStorage(
        SessionRecord(
            dc_id=2,
            auth_key=AuthKey(dc_id=2, key=server.auth_key),
            dc_options=(DCOption(id=2, ip_address=server.endpoint.host, port=server.endpoint.port),),
            user=UserIdentity(id=peers + 1),
            peers=entries,
            metadata={"server_salt": server.server_salt},
        )
    )


def _messages(user: types.User, ids: range) -> tuple[types.Message, ...]:
    """Build generated text messages with UTF-16 formatting offsets after an astral character.

    Args:
        user: Sender and private conversation peer.
        ids: Ordered IDs for one envelope or page.
    """
    peer = types.PeerUser(user_id=user.id)
    entities = (types.MessageEntityBold(offset=0, length=5), types.MessageEntityCode(offset=9, length=8))
    return tuple(
        types.Message(id=i, peer_id=peer, from_id=peer, message=f"Hello 👋 {i:08d}", date=_DATE + i, entities=entities)
        for i in ids
    )


def _verify_messages(actual: tuple[Message | None, ...], expected: tuple[types.Message, ...]) -> None:
    """Check all public values and their raw sources in wire order, outside timing and allocation tracing.

    Args:
        actual: Materialized public results or messages passed to handlers.
        expected: Generated messages submitted by the fixture.
    """
    if not isinstance(actual, tuple) or len(actual) != len(expected):
        raise RuntimeError("incomplete or unmaterialized delivery")
    for item, raw in zip(actual, expected, strict=True):
        if (
            not isinstance(item, Message)
            or item.id != raw.id
            or item.text != raw.message
            or item.entities != raw.entities
            or item.date != datetime.fromtimestamp(raw.date, UTC)
            or item.peer.kind != "user"
            or item.peer.id != raw.peer_id.user_id
            or item.raw != raw
        ):
            raise RuntimeError(f"wrong or reordered public message, expected {raw.id}")


def _push(user: types.User, width: int, index: int) -> tuple[tuple[types.Message, ...], bytes]:
    """Create one in-order update with independent message and envelope counters.

    Args:
        user: Sender and private conversation peer.
        width: Number of messages in each pushed envelope.
        index: Zero-based position after the initial state RPC.
    """
    start = 2 + index * width
    expected = _messages(user, range(start, start + width))
    updates = tuple(types.UpdateNewMessage(message=message, pts=message.id, pts_count=1) for message in expected)
    body = types.Updates(updates=updates, users=(user,), chats=(), date=expected[-1].date, seq=index + 2).serialize()
    return expected, body


async def _case(*, push: bool, peers: int, width: int, warmup: int, runs: int, memory: bool) -> dict[str, Any]:
    """Measure a single workload on a fresh warm connection, then verify its committed state.

    Args:
        push: Measure push-to-handler delivery when true, otherwise public history calls.
        peers: Number of preexisting saved users.
        width: Message count per envelope or history page.
        warmup: Excluded operations before timed samples.
        runs: Retained operations per case.
        memory: Trace one additional operation after the timed samples.
    """
    server = _DeliveryServer(peers)
    samples: list[float] = []
    first_samples: list[float] = []
    trace = None
    operations = warmup + runs + int(memory)
    received: list[tuple[int, NewMessage]] = []
    delivered = asyncio.Event()
    async with server:
        storage = _storage(server, peers)
        client = Client(
            ClientConfig(
                api_id=1,
                api_hash="offline",
                session_storage=storage,
                transport=server.config,
                auto_refresh_dc_options=False,
                max_request_retries=0,
                update_queue_overflow="raise",
                request_timeout=5,
            )
        )

        @client.on(NewMessage)
        def record(update: NewMessage) -> None:
            """Timestamp handler entry before inspecting the delivered contents.

            Args:
                update: Public event from normal client dispatch.
            """
            received.append((time.perf_counter_ns(), update))
            if len(received) == width:
                delivered.set()

        async with client:
            writer = server.writer
            if writer is None or not server.initialized:
                raise RuntimeError("client did not initialize its update cursor")
            history = {} if push else server.prepare_history(width)
            for index in range(operations):
                if push:
                    expected, body = _push(server.user, width, index)
                    frame = server.frame(body)
                    received.clear()
                    delivered.clear()
                else:
                    offset = (index % 2 + 1) * width + 1
                    expected = history[offset]
                    body = server.pages[offset, width]
                tracing = index == warmup + runs
                async with asyncio.timeout(10):
                    if tracing:
                        gc.collect()
                        tracemalloc.start()
                    try:
                        if push:
                            started = time.perf_counter_ns()
                            writer.write(frame)
                            await delivered.wait()
                            finished = received[-1][0]
                        else:
                            started = time.perf_counter_ns()
                            messages = await client.get_history(server.user.id, limit=width, offset_id=offset)
                            finished = time.perf_counter_ns()
                        if tracing:
                            retained, peak = tracemalloc.get_traced_memory()
                            trace = {"retained_bytes": retained, "peak_bytes": peak}
                    finally:
                        if tracing:
                            tracemalloc.stop()
                if push:
                    _verify_messages(tuple(event.message for _, event in received), expected)
                else:
                    _verify_messages(messages, expected)
                    del messages
                if index >= warmup and not tracing:
                    samples.append((finished - started) / 1_000_000)
                    if push:
                        first_samples.append((received[0][0] - started) / 1_000_000)
            saved = session_record_from_mapping(await storage.load() or {})
            cursor = saved.update_state
            expected_cursor = (1 + width * operations, 1 + operations) if push else (1, 1)
            if (cursor.pts, cursor.seq) != expected_cursor or server.history_requests != (0 if push else operations):
                raise RuntimeError("wrong saved cursor or unexpected number of history calls")
            if not push and received:
                raise RuntimeError("history retrieval emitted an unsolicited NewMessage")
            sender = next(peer for peer in saved.peers if peer.id == server.user.id)
            if (
                len(saved.peers) != peers
                or saved.user is None
                or saved.user.id != peers + 1
                or sender.kind != "user"
                or sender.username != server.user.username
                or sender.access_hash != server.user.access_hash
                or (sender.raw or {}).get("first_name") != server.user.first_name
            ):
                raise RuntimeError("saved peers do not match the observed sender")
        if server.errors or server.connections_accepted != 1:
            raise RuntimeError("loopback server failed or reconnected") from (
                server.errors[0] if server.errors else None
            )
    return {
        "name": "new_message" if push else "get_history",
        "peers": peers,
        "messages_per_operation": width,
        "tl_body_bytes": len(body),
        "verified_messages": operations * width,
        "history_requests": server.history_requests,
        "saved_pts": cursor.pts,
        "saved_seq": cursor.seq,
        "samples_ms": samples,
        "statistics_ms": sample_statistics(samples),
        "first_handler_samples_ms": first_samples if push else None,
        "first_handler_statistics_ms": sample_statistics(first_samples) if push else None,
        "tracemalloc": trace,
    }


async def _run(args: argparse.Namespace) -> dict[str, Any]:
    """Collect one distribution per operation and fixture size without combining unlike workloads.

    Args:
        args: Validated sampling configuration.
    """
    if args.memory and tracemalloc.is_tracing():
        raise RuntimeError("use --no-memory when another profiler owns tracemalloc")
    warmup = 2 if args.mode == "smoke" else 10
    results = []
    for peers in args.peers:
        for push, sizes in ((True, args.widths), (False, args.pages)):
            for width in sizes:
                results.append(
                    await _case(push=push, peers=peers, width=width, warmup=warmup, runs=args.runs, memory=args.memory)
                )
    return build_benchmark_report(
        benchmark="delivery",
        mode=args.mode,
        warmup=warmup,
        samples=(),
        unit="ms_per_operation",
        configuration={
            "peers": args.peers,
            "widths": args.widths,
            "pages": args.pages,
            "runs": args.runs,
            "native_crypto": native_available(),
            "native_framing": native_transport_available(),
            "native_tl_available": native_fast_paths_available(),
            "transport": "tcp_intermediate",
            "fixture": "One warm Client per case with in-memory saved peers and a loopback fake. Each envelope or page contains one full user and two formatting entities per message. Sizes are serialized TL body bytes before RPC wrapping and encryption.",
            "new_message": "Preframed encrypted packet write through loopback, client decode, update commit and entry to the last synchronous NewMessage callback. First handler entry is reported separately.",
            "get_history": "Client.get_history with numeric peer lookup through return of the full public tuple. Includes encrypted loopback and fake request decoding and response encryption. Two pre-serialized pages alternate.",
            "memory": args.memory,
            "allocation_scope": "One extra operation after timing. Traced Python allocations include both loopback endpoints and retained results. Excludes native heaps, prebuilt fixtures and warm state.",
            "verification": "Counts include warmups and the optional allocation trial. Message and saved state checks run outside timing.",
        },
        results=results,
    )


def main(argv: Sequence[str] | None = None) -> int:
    """Print the normalized report and optionally persist it as JSON.

    Args:
        argv: CLI tokens, or None to read the process command line.
    """
    args = parse_args(argv)
    report = event_loop.run(_run(args))
    if args.json is not None:
        write_benchmark_report(args.json, report)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
