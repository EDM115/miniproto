"""Run deterministic, in-process benchmarks for representative miniproto runtime paths.

Synthetic payloads, in-memory storage, fake invokers and a never-connected sender isolate local runtime costs. Standard cases report best and median times across ten runs. Replay-window and peer-cache cases report nanoseconds per operation. Pass ``--check`` to enforce their host-relative timing targets.
"""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import statistics
import sys
import tempfile
import time
import tracemalloc
from collections.abc import Awaitable, Callable, Mapping, Sequence
from dataclasses import dataclass, field, fields, is_dataclass
from datetime import UTC, datetime
from functools import partial
from pathlib import Path
from typing import Any

from miniproto import Client, ClientConfig, event_loop
from miniproto.client import _CachedSessionStorage
from miniproto.config import TransportConfig
from miniproto.connection.sender import MTProtoSender, _compressed_query
from miniproto.connection.transport import ConnectionEndpoint
from miniproto.media import (
    DEFAULT_CHUNK_SIZE,
    DownloadRangeCache,
    decrypt_cdn_chunk,
    download_file,
    iter_download,
    upload_file,
)
from miniproto.mtproto.codec import GzipPacked, decode_message_body
from miniproto.mtproto.state import MTProtoState
from miniproto.peers import (
    USERNAME_CACHE_TTL,
    PeerCache,
    _entry_has_username,
    _normalize_phone,
    _normalize_username,
    _resolve_numeric_peer_from_record,
)
from miniproto.raw import functions, types
from miniproto.session.models import PeerCacheEntry, SessionRecord, UserIdentity, session_record_from_mapping
from miniproto.session.storage import InMemorySessionStorage
from miniproto.tl import decode_object
from miniproto.types import NewMessage, Peer, Update
from miniproto.updates.manager import UpdateManager


@dataclass(frozen=True, slots=True)
class BenchmarkResult:
    """Aggregate wall-clock timing for one benchmark case.

    Attributes:
        name: Stable benchmark output label.
        runs: Number of complete measured invocations.
        best_ms: Minimum wall-clock duration in milliseconds.
        median_ms: Median wall-clock duration in milliseconds.
    """

    name: str
    runs: int
    best_ms: float
    median_ms: float


@dataclass(frozen=True, slots=True)
class AsyncBenchmarkCase:
    """Named asynchronous benchmark workload invoked once per measured run.

    Attributes:
        name: Stable output label for the synthetic comparison case.
        func: Zero-argument awaitable synthetic workload; it has no live transport boundary.
    """

    name: str
    func: Callable[[], Awaitable[object]]


@dataclass(slots=True)
class UploadInvoker:
    """Fake upload RPC invoker that records requests and always returns ``BoolTrue``.

    Attributes:
        requests: Raw synthetic upload requests observed in benchmark memory.
    """

    requests: list[object] = field(default_factory=list)

    async def __call__(self, request: object, **kwargs: object) -> object:
        """Record ``request`` without network I/O and return a successful synthetic response.

        Args:
            request: Synthetic raw upload request to retain for workload validation.
            kwargs: Ignored forwarded ``**kwargs`` accepted for invoker compatibility.
        """
        self.requests.append(request)
        return types.BoolTrue()


@dataclass(slots=True)
class DownloadInvoker:
    """Fake ``upload.getFile`` invoker serving slices from an in-memory benchmark payload.

    Attributes:
        payload: Immutable synthetic source bytes sliced by requested offsets and limits.
        requests: Raw file requests observed without any network I/O.
    """

    payload: bytes
    requests: list[object] = field(default_factory=list)

    async def __call__(self, request: object, **kwargs: object) -> object:
        """Record and validate a file request, then return its requested payload slice.

        Raises:
            TypeError: If the workload sends a request other than ``upload.getFile``.

        Args:
            request: Synthetic file request whose offset and limit select payload bytes.
            kwargs: Ignored forwarded ``**kwargs`` accepted for invoker compatibility.
        """
        self.requests.append(request)
        if not isinstance(request, functions.UploadGetFile):
            raise TypeError(f"unexpected download request: {type(request).__name__}")
        offset = int(request.offset)
        limit = int(request.limit)
        chunk = self.payload[offset : offset + limit]
        return types.UploadFile(type=types.StorageFileUnknown(), mtime=1_700_000_000, bytes=chunk)


@dataclass(slots=True)
class ConcurrentInvoker:
    """Synthetic awaitable invoker that yields once to measure pending-task scheduling.

    Attributes:
        count: Number of benchmark invocations that reached the cooperative yield.
    """

    count: int = 0

    async def __call__(self, request: object) -> object:
        """Count one invocation, cooperatively yield and return a synthetic success value.

        Args:
            request: Ignored synthetic request accepted to match an RPC invoker protocol.
        """
        self.count += 1
        await asyncio.sleep(0)
        return types.BoolTrue()


@dataclass(slots=True)
class _PreparedReply:
    """Deliver one pre-encoded RPC reply without introducing a network or encryption cost.

    Attributes:
        method: Expected raw request instance on the already initialized connection.
        reply: Complete wire result, as a slice of a decrypted envelope would appear.
        is_connected: Whether this synthetic sender is available to the client.
        connection_initialized: Whether the first-call wrappers can be omitted.
    """

    method: object
    reply: memoryview
    is_connected: bool = True
    connection_initialized: bool = True

    async def request(self, body: object, **kwargs: object) -> memoryview:
        """Return the same immutable reply to each matching method.

        Args:
            body: Original method passed through the production invocation path.
            **kwargs: Dispatch flags and deadlines that require no synthetic waiting.
        """
        if body is not self.method:
            raise AssertionError("unexpected method or connection initializer")
        return self.reply

    async def disconnect(self) -> None:
        """Retire the prepared sender."""
        self.is_connected = False


class CountingPeerBackendStorage(InMemorySessionStorage):
    """In-memory session backend instrumented to count underlying ``load`` calls."""

    def __init__(self, initial: SessionRecord) -> None:
        """Initialize the inherited record and reset the backend load counter.

        Args:
            initial: Synthetic session record returned by each in-memory backend load.
        """
        super().__init__(initial)
        self.load_count = 0

    async def load(self):
        """Count and delegate an in-memory session load."""
        self.load_count += 1
        return await super().load()


class CountingCachedPeerStorage(_CachedSessionStorage):
    """Cached storage wrapper instrumented to count wrapper-level loads."""

    def __init__(self, storage: CountingPeerBackendStorage) -> None:
        """Wrap the counting backend and reset the wrapper load counter.

        Args:
            storage: Instrumented in-memory backend delegated to by the cache wrapper.
        """
        super().__init__(storage)
        self.load_count = 0

    async def load(self):
        """Count and delegate a cached session load."""
        self.load_count += 1
        return await super().load()


def main(argv: Sequence[str] | None = None) -> int:
    """Parse command-line arguments, print event-loop metadata and run all synthetic cases.

    Args:
        argv: Optional CLI arguments, including ``--check`` for local timing targets.

    Returns:
        Zero after every benchmark and speed gate completes.
    """
    parser = argparse.ArgumentParser(description="Benchmark representative miniproto runtime paths")
    parser.add_argument(
        "--check",
        action="store_true",
        help="enforce relative replay-window and peer lookup latency targets on this host",
    )
    args = parser.parse_args(argv)
    print(
        f"preferred_event_loop_backend={event_loop.backend_name()} "
        f"legacy_policy_installed={event_loop.installed()} version={event_loop.backend_version()}"
    )
    return event_loop.run(_main(check_timings=args.check))


async def _main(*, check_timings: bool = False) -> int:
    """Run fixed-size synthetic workloads and print their results.

    Args:
        check_timings: Enforce the local relative latency targets.
    """
    loop = asyncio.get_running_loop()
    print(f"benchmark_event_loop={type(loop).__module__}.{type(loop).__name__}")
    _benchmark_request_compression()
    await _bench_prepared_replies()
    payload = bytes((index * 17) % 256 for index in range(8 * 1024 * 1024))
    large_upload = payload * 2
    fragment = payload[:1024]
    cases = (
        AsyncBenchmarkCase("update_dispatch_10k", lambda: _bench_update_dispatch(10_000)),
        AsyncBenchmarkCase("media_upload_8m_concurrency_8", lambda: _bench_upload(payload)),
        AsyncBenchmarkCase("media_upload_single_part_2k_100", lambda: _bench_small_uploads(payload[:2048])),
        AsyncBenchmarkCase("media_upload_16m_yielding", lambda: _bench_upload_parts(large_upload)),
        AsyncBenchmarkCase("media_upload_spool_4m_1k_chunks", lambda: _bench_fragments(fragment, streaming=False)),
        AsyncBenchmarkCase("media_upload_stream_4m_1k_chunks", lambda: _bench_fragments(fragment, streaming=True)),
        AsyncBenchmarkCase("media_download_8m", lambda: _bench_download(payload)),
        AsyncBenchmarkCase("tl_upload_get_file_encode_10k", lambda: _bench_tl_upload_get_file_encode(10_000)),
        AsyncBenchmarkCase("tl_upload_file_decode_100", lambda: _bench_tl_upload_file_decode(100)),
    )
    for case in cases:
        result = await _run(case.name, case.func)
        print(f"{result.name}: best={result.best_ms:.3f}ms median={result.median_ms:.3f}ms runs={result.runs}")
    await _bench_download_variants()
    for first_ms in (3, 70):
        elapsed = await _bench_staged_download(first_ms)
        print(f"staged_download_16m: first_part_ms={first_ms} other_part_ms=3 median_ms={elapsed:.3f} runs=10")
    replay_costs = {}
    for retained in (0, 4096, 8192):
        replay_costs[retained] = _replay_window_ns(retained)
        print(f"replay_window_{retained}: median_ns_per_message={replay_costs[retained]:.1f}")
    if check_timings and replay_costs[8192] > 8 * replay_costs[0]:
        raise RuntimeError("full replay window costs more than 8x the initially empty window")
    sender = _benchmark_sender(max_pending_rpcs=100_001)
    noop = await _run("pending_slot_noop_100k", lambda: _bench_pending_slot_noop(100_000))
    slots = await _run("pending_slot_reserve_release_100k", lambda: _bench_pending_slot_pairs(sender, 100_000))
    for result in (noop, slots):
        print(f"{result.name}: best={result.best_ms:.3f}ms median={result.median_ms:.3f}ms runs={result.runs}")
    print(
        "pending_slot_reserve_release_delta: "
        f"best_ns_per_pair={(slots.best_ms - noop.best_ms) * 1_000_000 / 100_000:.1f} "
        f"median_ns_per_pair={(slots.median_ms - noop.median_ms) * 1_000_000 / 100_000:.1f} "
        f"best_overhead_pct={(slots.best_ms / noop.best_ms - 1) * 100:.1f}% "
        f"median_overhead_pct={(slots.median_ms / noop.median_ms - 1) * 100:.1f}%"
    )
    scheduling = await _run("synthetic_pending_requests_1k", lambda: _bench_pending_requests(1_000))
    contended_sender = _benchmark_sender(max_pending_rpcs=1_000)
    contended = await _run(
        "pending_slot_held_burst_1k", lambda: _bench_pending_slot_held_burst(contended_sender, 1_000)
    )
    for result in (scheduling, contended):
        print(f"{result.name}: best={result.best_ms:.3f}ms median={result.median_ms:.3f}ms runs={result.runs}")
    print(
        "pending_slot_held_burst_delta: "
        f"best_us_per_task={(contended.best_ms - scheduling.best_ms) * 1_000 / 1_000:.3f} "
        f"median_us_per_task={(contended.median_ms - scheduling.median_ms) * 1_000 / 1_000:.3f} "
        f"best_overhead_pct={(contended.best_ms / scheduling.best_ms - 1) * 100:.1f}% "
        f"median_overhead_pct={(contended.median_ms / scheduling.median_ms - 1) * 100:.1f}%"
    )
    await _bench_peer_cache_10k(check_timings=check_timings)
    await _bench_peer_observations_10k()
    for cached in (1000, 10_000):
        for with_user in (False, True):
            elapsed = await _bench_update_commit(cached, with_user=with_user)
            print(f"update_commit_32: peers={cached} user_per_envelope={int(with_user)} median_ms={elapsed:.3f}")
    for path, size in (("sparse", 1), ("short", 32), ("channel", 32), ("difference", 1000)):
        elapsed = await _bench_update_commit(10_000, with_user=path == "sparse", path=path, batch_size=size)
        print(
            f"update_commit_{path}_{size}: peers=10000 channels={1000 if path == 'channel' else 0} median_ms={elapsed:.3f} runs=6"
        )
    return 0


def _benchmark_request_compression() -> None:
    """Measure gzip selection CPU time and boxed TL bytes on pre-serialized requests without network or encryption"""
    examples = {
        "message": functions.MessagesSendMessage(
            peer=types.InputPeerSelf(),
            message="Quarterly report\n" + "\n".join(f"Item {i}: checked" for i in range(90)),
            random_id=1,
        ).serialize(),
        "batch": functions.MessagesGetMessages(id=tuple(types.InputMessageID(id=i) for i in range(1, 101))).serialize(),
        "incompressible_control": hashlib.shake_256(b"benchmark").digest(16384),
    }
    for name, encoded in examples.items():
        decision = _compressed_query(encoded)
        if decision is not None:
            packed = decode_message_body(decision)
            if not isinstance(packed, GzipPacked) or packed.unpack() != encoded or len(decision) >= len(encoded):
                raise AssertionError("invalid or unprofitable gzip selection")
        samples = []
        for _ in range(7):
            start = time.perf_counter_ns()
            for _ in range(100):
                _compressed_query(encoded)
            samples.append((time.perf_counter_ns() - start) / 100)
        print(
            f"request_gzip_{name}: original_bytes={len(encoded)} wire_bytes={len(decision or encoded)} "
            f"selection_median_ns={statistics.median(samples):.0f}"
        )


def _replay_window_ns(retained: int, *, messages: int = 128, runs: int = 7) -> float:
    """Return median nanoseconds to validate and commit one fresh server message.

    Args:
        retained: Number of retained message IDs before each timed batch.
        messages: Number of fresh messages processed within each batch.
        runs: Number of independently seeded batches to sample.
    """
    samples = []
    now = 1_700_000_000
    first_id = (now << 32) | 1
    for _ in range(runs):
        state = MTProtoState(auth_key=bytes(256), session_id=1)
        for i in range(retained):
            state.commit_incoming(first_id + 4 * i, content_related=False, now=now)
        start = time.perf_counter_ns()
        for i in range(retained, retained + messages):
            msg_id = first_id + 4 * i
            window = state._incoming_replay_window()
            state.validate_incoming(msg_id, session_id=1, now=now, provisional_seen_msg_ids=window)
            window.add(msg_id)
            state.commit_incoming(msg_id, content_related=False, now=now)
        samples.append((time.perf_counter_ns() - start) / messages)
    return statistics.median(samples)


async def _run(name: str, func: Callable[[], Awaitable[object]], runs: int = 10) -> BenchmarkResult:
    """Measure ``runs`` complete awaits of one workload without a separate warm-up pass.

    Returns:
        Best and median wall-clock milliseconds measured with ``perf_counter``.

    Args:
        name: Stable result label for the measured workload.
        func: Zero-argument awaitable benchmark workload.
        runs: Number of complete in-process invocations; defaults to ten.
    """
    durations: list[float] = []
    for _ in range(runs):
        start = time.perf_counter()
        await func()
        durations.append((time.perf_counter() - start) * 1000)
    return BenchmarkResult(name=name, runs=runs, best_ms=min(durations), median_ms=statistics.median(durations))


async def _bench_prepared_replies(*, count: int = 1000, runs: int = 10) -> None:
    """Measure warm public invocation, decoding and local observation on two common replies.

    Args:
        count: Verified invocations per sample.
        runs: Retained samples per result type.
    """

    async def verify(client: Client, method: object, expected: object) -> None:
        """Check the complete decoded value on every invocation.

        Args:
            client: Connected client with an initialized synthetic sender.
            method: Method to dispatch through the ordinary raw API.
            expected: Full decoded result, including every state counter.
        """
        for _ in range(count):
            if await client.invoke(method) != expected:
                raise AssertionError("wrong prepared RPC result")

    state = types.UpdatesState(pts=1, qts=2, date=3, seq=4, unread_count=5)
    for label, method, encoded, expected in (
        ("state", functions.UpdatesGetState(), state.serialize(), state),
        (
            "upload_ack",
            functions.UploadSaveFilePart(file_id=13, file_part=0, bytes=b"part"),
            types.BoolTrue().serialize(),
            True,
        ),
    ):
        config = ClientConfig(
            api_id=1, api_hash="offline", auto_refresh_dc_options=False, session_storage=InMemorySessionStorage()
        )
        client = Client(config)
        client._sender = _PreparedReply(method, memoryview(encoded))
        async with client:
            batch = partial(verify, client, method, expected)
            await batch()
            result = await _run(f"rpc_prepared_{label}_{count}", batch, runs=runs)
            print(f"{result.name}: best={result.best_ms:.3f}ms median={result.median_ms:.3f}ms runs={result.runs}")


async def _bench_update_dispatch(count: int) -> int:
    """Measure public update queue/iterator dispatch for ``count`` synthetic updates.

    Args:
        count: Number of synthetic updates emitted and consumed without an RPC path.
    """
    manager = UpdateManager(
        ClientConfig(api_id=1, api_hash="hash", update_queue_size=count + 1), InMemorySessionStorage(), _noop_invoke
    )
    consumed = 0

    async def consume() -> None:
        """Drain exactly the benchmark's emitted updates before returning."""
        nonlocal consumed
        async for _update in manager.iter_updates():
            consumed += 1
            if consumed >= count:
                return

    consumer = asyncio.create_task(consume())
    for index in range(count):
        await manager.emit_update(Update(raw=index))
    await consumer
    return consumed


async def _bench_update_commit(
    peer_count: int, *, with_user: bool, path: str = "common", batch_size: int = 32
) -> float:
    """Time six warmed commits of decoded messages, excluding network, handlers and fixture construction.

    Args:
        peer_count: Number of cached user records before the first transaction.
        with_user: Attach the sender to every ordinary envelope to exercise entity reconciliation.
        path: Common or sparse envelopes, abbreviated messages, an active channel among 1000 cursors, or a reversed common difference page.
        batch_size: Number of fresh messages processed in each transaction.
    """
    entries = tuple(PeerCacheEntry(id=i + 1, kind="user", access_hash=i + 100) for i in range(peer_count))
    channels = (
        {str(i): {"pts": 1, "date": "2026-01-01T00:00:00+00:00"} for i in range(1, 1001)} if path == "channel" else {}
    )
    account = UserIdentity(id=peer_count + 1) if path == "short" else None
    record = SessionRecord(
        dc_id=2, peers=entries, user=account, metadata={"updates": {"channels": channels}} if channels else {}
    )
    backend = InMemorySessionStorage(record)
    storage = _CachedSessionStorage(backend)
    manager = UpdateManager(ClientConfig(api_id=1, api_hash="offline"), storage, _noop_invoke)
    durations = []
    try:
        for batch in range(7):
            envelopes: list[object] = []
            messages: list[types.Message] = []
            first = batch * batch_size + 1
            last = first + batch_size - 1
            for i in range(first, last + 1):
                if path == "short":
                    envelopes.append(
                        types.UpdateShortMessage(
                            id=i, user_id=1, message="Hello", date=1_800_000_000 + i, pts=i, pts_count=1
                        )
                    )
                    continue
                message = types.Message(
                    id=i,
                    peer_id=types.PeerChannel(channel_id=1000) if channels else types.PeerUser(user_id=1),
                    from_id=types.PeerUser(user_id=1),
                    date=1_800_000_000 + i,
                    message="Hello",
                )
                if path == "difference":
                    messages.append(message)
                    continue
                update = (
                    types.UpdateNewChannelMessage(message=message, pts=i + 1, pts_count=1)
                    if channels
                    else types.UpdateNewMessage(message=message, pts=i, pts_count=1)
                )
                users = (types.User(id=1, access_hash=100, first_name="Test"),) if with_user else ()
                envelopes.append(types.Updates(updates=(update,), users=users, chats=(), date=message.date, seq=i))
            if messages:
                state = types.UpdatesState(pts=last, qts=0, seq=last, date=1_800_000_000 + last, unread_count=0)
                envelopes.append(
                    types.UpdatesDifference(
                        new_messages=tuple(reversed(messages)),
                        new_encrypted_messages=(),
                        other_updates=(),
                        users=(),
                        chats=(),
                        state=state,
                    )
                )
            start = time.perf_counter_ns()
            events = await manager._commit_updates(envelopes)
            durations.append(time.perf_counter_ns() - start)
            ids = [event.message.id for event in events if isinstance(event, NewMessage) and event.message]
            if len(events) != batch_size or ids != list(range(first, last + 1)):
                raise RuntimeError("update burst lost or reordered a message")
        committed = session_record_from_mapping(await backend.load() or {})
        total = 7 * batch_size
        expected = (0 if channels else total, 0 if path == "short" else total)
        if (committed.update_state.pts, committed.update_state.seq) != expected or len(committed.peers) != peer_count:
            raise RuntimeError("update burst persisted the wrong cursor or peer count")
        if channels and committed.metadata["updates"]["channels"]["1000"]["pts"] != total + 1:
            raise RuntimeError("channel burst persisted the wrong independent counter")
        if with_user and (committed.peers[0].raw or {}).get("first_name") != "Test":
            raise RuntimeError("update burst lost the observed sender")
        return statistics.median(durations[1:]) / 1_000_000
    finally:
        await storage.close()


async def _bench_upload(payload: bytes) -> int:
    """Measure 8-way synthetic media upload chunking against an in-memory success invoker.

    Args:
        payload: Synthetic immutable source bytes; no file, session or live request is used.
    """
    invoker = UploadInvoker()
    result = await upload_file(
        invoker, payload, file_name="bench.bin", part_size=DEFAULT_CHUNK_SIZE, concurrency=8, file_id=123
    )
    return result.size


async def _bench_small_uploads(payload: bytes) -> None:
    """Time one hundred complete small uploads with checksum and an immediate success response.

    Args:
        payload: Single-part sample reused by all one hundred calls.
    """
    for _ in range(100):
        if await _bench_upload(payload) != len(payload):
            raise RuntimeError("single-part upload size mismatch")


async def _bench_upload_parts(payload: bytes) -> None:
    """Measure large-file slicing and scheduling with one cooperative yield per RPC and no retained requests.

    Args:
        payload: Immutable, preallocated contents of a file above the MD5 threshold.
    """
    received = 0

    async def accept(request: object, **kwargs: object) -> bool:
        """Acknowledge one full big-file part after yielding to other senders.

        Args:
            request: Generated big-file part request to count.
            kwargs: Forwarded media request options.
        """
        nonlocal received
        if not isinstance(request, functions.UploadSaveBigFilePart):
            raise TypeError("expected a big-file part")
        await asyncio.sleep(0)
        received += len(request.bytes)
        return True

    result = await upload_file(accept, payload, file_id=123)
    if received != result.size or received != len(payload):
        raise RuntimeError("big-file upload size mismatch")


async def _bench_fragments(fragment: bytes, *, streaming: bool) -> None:
    """Upload a synchronous iterable in 4096 fragments, including spool I/O and MD5 only in ordinary mode.

    Args:
        fragment: Reused one-KiB source chunk.
        streaming: Send full parts as they form and a final marker at EOF.
    """
    result = await upload_file(UploadInvoker(), (fragment for _ in range(4096)), streaming=streaming, file_id=123)
    if result.size != len(fragment) * 4096 or result.big != streaming:
        raise RuntimeError("fragmented upload size or mode mismatch")


async def _bench_download(payload: bytes) -> int:
    """Measure synthetic file download assembly from an in-memory payload provider.

    Args:
        payload: Synthetic immutable bytes returned by the loopback file invoker.
    """
    invoker = DownloadInvoker(payload)
    location = types.InputDocumentFileLocation(id=1, access_hash=2, file_reference=b"ref", thumb_size="")
    result = await download_file(
        invoker, location, limit=len(payload), part_size=DEFAULT_CHUNK_SIZE, total_size=len(payload)
    )
    return result.bytes_downloaded


async def _bench_download_variants() -> None:
    """Measure 4 MiB download variants with distinct 4 KiB blocks and an in-process source.

    The timings include request generation, response slicing and output validation. The streaming cases consume each part before requesting more. Fixture encryption, 128 KiB hash generation and cache priming happen before timing. A separate warmed pass measures peak traced Python allocations, excluding fixture buffers and native allocations.
    """
    small_part = 4096
    data = b"".join(index.to_bytes(2, "little") * (small_part // 2) for index in range(1024))
    location = types.InputDocumentFileLocation(id=1, access_hash=2, file_reference=b"ref", thumb_size="")
    cache = DownloadRangeCache(max_bytes=len(data))
    for offset in range(0, len(data), small_part):
        await cache.put("cached", offset, small_part, data[offset : offset + small_part])
    block = 128 * 1024
    hashes = tuple(
        types.FileHash(offset=offset, limit=block, hash=hashlib.sha256(data[offset : offset + block]).digest())
        for offset in range(0, len(data), block)
    )
    key, iv = bytes(range(32)), bytes(16)
    ciphertext = decrypt_cdn_chunk(data, key=key, iv=iv)
    redirect = types.UploadFileCdnRedirect(
        dc_id=4, file_token=b"synthetic", encryption_key=key, encryption_iv=iv, file_hashes=hashes
    )

    class Source:
        """Serve the same file through plain, verified and CDN paths."""

        async def __call__(self, request: object, **_kwargs: object) -> object:
            """Answer a synthetic origin request.

            Args:
                request: File or hash metadata request.
                **_kwargs: Unused invocation controls.
            """
            if isinstance(request, functions.UploadGetFileHashes):
                return hashes
            assert isinstance(request, functions.UploadGetFile)
            if request.cdn_supported:
                return redirect
            return types.UploadFile(
                type=types.StorageFileUnknown(), mtime=0, bytes=data[request.offset : request.offset + request.limit]
            )

        async def invoke_cdn(self, request: object, **_kwargs: object) -> types.UploadCdnFile:
            """Return only the requested ciphertext.

            Args:
                request: Aligned CDN file request.
                **_kwargs: Unused invocation controls.
            """
            assert isinstance(request, functions.UploadGetCdnFile)
            return types.UploadCdnFile(bytes=ciphertext[request.offset : request.offset + request.limit])

    source = Source()

    async def assemble() -> None:
        """Materialize 1,024 small parts to expose per-request and writer scheduling costs."""
        result = await download_file(source, location, total_size=len(data), part_size=small_part, cdn_supported=False)
        if result.data != data:
            raise RuntimeError("small-part download returned incorrect bytes")

    async def cache_miss(request: object, **_kwargs: object) -> object:
        """Reject an unintended origin request during a warm-cache measurement.

        Args:
            request: Unexpected request to identify in the benchmark failure.
            **_kwargs: Unused invocation controls.
        """
        raise RuntimeError(f"warm-cache benchmark sent {type(request).__name__}")

    async def stream(mode: str) -> None:
        """Read the entire file in order and validate bytes without assembling the output.

        Args:
            mode: Unknown-size, verified origin, CDN or warm-cache access.
        """
        received = 0
        cached = mode == "cached"
        async for part in iter_download(
            cache_miss if cached else source,
            location,
            total_size=None if mode == "unknown" else len(data),
            part_size=small_part if cached else DEFAULT_CHUNK_SIZE,
            adaptive_part_size=False,
            cdn_supported=mode == "cdn",
            verify_plain_hashes=mode == "verified",
            range_cache=cache if cached else None,
            range_cache_key="cached" if cached else None,
        ):
            if not data.startswith(part, received):
                raise RuntimeError(f"incorrect {mode} stream at offset {received}")
            received += len(part)
            del part
        if received != len(data):
            raise RuntimeError(f"incomplete {mode} stream")

    cases = (
        AsyncBenchmarkCase("media_download_4m_parts_4k", assemble),
        AsyncBenchmarkCase("media_stream_4m_unknown_parts_512k", lambda: stream("unknown")),
        AsyncBenchmarkCase("media_stream_4m_verified_parts_512k", lambda: stream("verified")),
        AsyncBenchmarkCase("media_stream_4m_cdn_parts_512k", lambda: stream("cdn")),
        AsyncBenchmarkCase("media_stream_4m_cached_parts_4k", lambda: stream("cached")),
    )
    for case in cases:
        result = await _run(case.name, case.func)
        print(f"{result.name}: best={result.best_ms:.3f}ms median={result.median_ms:.3f}ms runs={result.runs}")
        if not tracemalloc.is_tracing():
            tracemalloc.start()
            try:
                await case.func()
                peak = tracemalloc.get_traced_memory()[1]
            finally:
                tracemalloc.stop()
            print(f"{result.name}_memory: peak_traced_bytes={peak}")


async def _bench_staged_download(first_ms: int) -> float:
    """Time private file writes and atomic publication using four slots and a four-part byte window.

    Args:
        first_ms: Simulated first request latency. The other 63 requests take 3 ms each.
    """
    chunk = 256 * 1024
    data = b"".join(bytes([index]) * chunk for index in range(64))
    location = types.InputDocumentFileLocation(id=1, access_hash=2, file_reference=b"ref", thumb_size="")
    samples = []

    async def fetch(request: object, **_kwargs: object) -> types.UploadFile:
        """Return a distinct payload for each offset after its simulated network delay

        Args:
            request: Generated Telegram request, optionally wrapped in invocation helpers.
            **_kwargs: Forwarded download controls unused by the simulated network.
        """
        assert isinstance(request, functions.UploadGetFile)
        await asyncio.sleep(first_ms / 1000 if request.offset == 0 else 0.003)
        return types.UploadFile(
            type=types.StorageFileUnknown(), mtime=0, bytes=data[request.offset : request.offset + request.limit]
        )

    with tempfile.TemporaryDirectory() as root:
        path = Path(root) / "download.bin"
        for _ in range(10):
            start = time.perf_counter()
            result = await download_file(
                fetch,
                location,
                path,
                part_size=chunk,
                total_size=len(data),
                concurrency=4,
                max_in_flight_bytes=chunk * 4,
                adaptive_part_size=False,
                adaptive_concurrency=False,
                launch_stagger=False,
            )
            samples.append(1000 * (time.perf_counter() - start))
            if result.bytes_downloaded != len(data) or await asyncio.to_thread(path.read_bytes) != data:
                raise RuntimeError("staged download returned incorrect bytes")
    return statistics.median(samples)


async def _bench_tl_upload_get_file_encode(count: int) -> int:
    """Serialize one fixed ``upload.getFile`` request ``count`` times and return encoded bytes.

    Args:
        count: Fixed number of request serializations included in the local timing.
    """
    request = functions.UploadGetFile(
        precise=True,
        cdn_supported=True,
        location=types.InputDocumentFileLocation(id=1, access_hash=2, file_reference=b"ref", thumb_size=""),
        offset=0,
        limit=DEFAULT_CHUNK_SIZE,
    )
    total = 0
    for _ in range(count):
        total += len(request.serialize())
    return total


async def _bench_tl_upload_file_decode(count: int) -> int:
    """Decode one fixed ``upload.File`` payload ``count`` times and validate each result.

    Args:
        count: Fixed number of local object decodes included in the timing.
    """
    encoded = types.UploadFile(
        type=types.StorageFileUnknown(), mtime=1_700_000_000, bytes=b"x" * DEFAULT_CHUNK_SIZE
    ).serialize()
    total = 0
    for _ in range(count):
        decoded, offset = decode_object(encoded)
        if offset != len(encoded) or not isinstance(decoded, types.UploadFile):
            raise AssertionError("upload.File decode benchmark produced an unexpected object")
        total += len(decoded.bytes)
    return total


async def _bench_pending_requests(count: int) -> int:
    """Measure cooperative scheduling of ``count`` synthetic pending invocations.

    Args:
        count: Number of in-process synthetic tasks created and awaited.
    """
    invoker = ConcurrentInvoker()
    await asyncio.gather(*(invoker(types.BoolTrue()) for _ in range(count)))
    return invoker.count


async def _bench_pending_slot_noop(count: int) -> int:
    """Measure the loop-only baseline used to isolate pending-slot pair overhead.

    Args:
        count: Number of local loop increments forming the comparison baseline.
    """
    completed = 0
    for _ in range(count):
        completed += 1
    return completed


async def _bench_pending_slot_pairs(sender: MTProtoSender, count: int) -> int:
    """Measure ``count`` reserve/release pairs and assert no pending-slot occupancy leaks.

    Args:
        sender: Never-connected loopback sender whose local pending-slot state is exercised.
        count: Number of reserve/release pairs included in the timing.
    """
    for _ in range(count):
        sender._reserve_pending_slot()
        sender._release_pending_slot()
    if sender.sender_state.pending_count != 0:
        raise AssertionError("pending slot pair benchmark leaked occupancy")
    return count


async def _bench_pending_slot_held_burst(sender: MTProtoSender, count: int) -> int:
    """Measure a burst that holds every pending slot until one shared gate opens.

    Args:
        sender: Never-connected loopback sender providing local pending-slot state.
        count: Number of synthetic tasks/slots held until the shared gate opens.
    """
    gate = asyncio.Event()

    async def hold_slot() -> None:
        """Reserve one slot until the gate opens, always releasing it on cancellation."""
        sender._reserve_pending_slot()
        try:
            await gate.wait()
        finally:
            sender._release_pending_slot()

    tasks = [asyncio.create_task(hold_slot()) for _ in range(count)]
    await asyncio.sleep(0)
    if sender.sender_state.pending_count != count:
        raise AssertionError("pending slot burst benchmark did not reserve every slot")
    gate.set()
    await asyncio.gather(*tasks)
    if sender.sender_state.pending_count != 0:
        raise AssertionError("pending slot burst benchmark leaked occupancy")
    return count


async def _bench_peer_observations_10k() -> None:
    """Measure direct entity observation through the built-in client cache and in-memory backend.

    The first save includes building any storage index. Repeated saves include extraction, durable merging and warm peer index reconciliation. The empty envelope measures scanning the same updates without a peer write.
    """
    entries = _peer_entries_10k()
    backend = InMemorySessionStorage(SessionRecord(dc_id=2, peers=entries))
    cache = PeerCache(ClientConfig(api_id=1, api_hash="offline"), _CachedSessionStorage(backend), _noop_peer_invoke)
    updates = tuple(
        types.UpdateNewMessage(
            message=types.Message(id=i, date=1, peer_id=types.PeerUser(user_id=i), message="hello"), pts=i, pts_count=1
        )
        for i in range(1, 1001)
    )
    users = tuple(types.User(id=i, access_hash=10_000_000 + i, username=f"observed_{i}") for i in range(1, 101))
    started = time.perf_counter_ns()
    await cache.remember_raw_entities(users[0])
    first = time.perf_counter_ns() - started
    if await cache.resolve_peer("@observed_1") != Peer(id=1, kind="user", access_hash=10_000_001):
        raise AssertionError("initial peer observation was not visible")
    print(f"peer_observation_10k: first_save_ms={first / 1_000_000:.3f}")
    warm = cache.index_stats
    runs = 7
    for count in (0, 1, len(users)):
        envelope = types.Updates(updates=updates, users=users[:count], chats=(), date=1, seq=1)
        samples = []
        for _ in range(runs):
            started = time.perf_counter_ns()
            await cache.remember_raw_entities(envelope)
            samples.append(time.perf_counter_ns() - started)
        print(
            f"peer_observation_10k: updates={len(updates)} users={count} "
            f"median_ms={statistics.median(samples) / 1_000_000:.3f} runs={runs}"
        )
    committed = session_record_from_mapping(await backend.load() or {})
    for original, observed in zip(entries, committed.peers, strict=True):
        if original.kind != "user" or original.id > len(users):
            if original != observed:
                raise AssertionError("peer observation changed an unrelated entry")
            continue
        user = users[original.id - 1]
        expected = 1 + 2 * runs if user.id == 1 else runs
        if (
            observed.id != user.id
            or observed.kind != "user"
            or observed.access_hash != user.access_hash
            or (observed.raw or {}).get("_miniproto_full_observation_revision") != expected
        ):
            raise AssertionError("peer observation dropped a full update")
        if await cache.resolve_peer(f"@observed_{user.id}") != Peer(
            id=user.id, kind="user", access_hash=user.access_hash
        ):
            raise AssertionError("peer observation did not update a username index")
    if cache.index_stats["rebuilds"] != warm["rebuilds"]:
        raise AssertionError("peer observations unexpectedly rebuilt the warm client index")


async def _bench_peer_cache_10k(*, check_timings: bool = False) -> None:
    """Benchmark a 10,000-entry peer cache against canonical scans and enforce local gates.

    Reports cold construction, warm lookup medians in nanoseconds, estimated incremental index heap and a one-entity incremental reconciliation. Set ``check_timings`` to enforce the local lookup speed target.

    Args:
        check_timings: Require each indexed lookup to meet the configured local speed target.
    """
    entries = _peer_entries_10k()
    record = SessionRecord(user=UserIdentity(id=50_000, access_hash=500_000, phone="+12025559999"), peers=entries)
    backend = CountingPeerBackendStorage(record)
    storage = CountingCachedPeerStorage(backend)
    cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, _noop_peer_invoke)
    user_entries = tuple(entry for entry in entries if entry.kind == "user")
    selected = (user_entries[333], user_entries[len(user_entries) // 2], user_entries[-334])
    kind_queries = tuple(Peer(id=entry.id, kind=entry.kind) for entry in selected)
    numeric_queries = tuple(entry.id for entry in selected)
    username_queries = tuple(f"@{entry.username}" for entry in selected)
    phone_queries = tuple(f"+{_normalize_phone(entry.phone)}" for entry in selected)
    expected_peers = tuple(Peer(id=entry.id, kind=entry.kind, access_hash=entry.access_hash) for entry in selected)
    cold_started = time.perf_counter_ns()
    cold_result = await cache.resolve_peer(kind_queries[0])
    cold_ns = time.perf_counter_ns() - cold_started
    if cold_result != expected_peers[0]:
        raise AssertionError("cold peer lookup parity failed")
    warm_wrapper_loads = storage.load_count
    warm_backend_loads = backend.load_count
    warm_stats = dict(cache.index_stats)
    if warm_wrapper_loads != 1 or warm_backend_loads != 1 or warm_stats["canonical_tuple_visits"] != len(entries):
        raise AssertionError("peer cache cold build did not visit/load the cached wrapper and backend exactly once")
    queries_by_kind = {
        "kind": kind_queries,
        "numeric": numeric_queries,
        "username": username_queries,
        "phone": phone_queries,
    }
    canonical_lookups = {
        "kind": lambda query: _legacy_kind_lookup(record, query),
        "numeric": lambda query: _legacy_numeric_lookup(record, query),
        "username": lambda query: _legacy_username_lookup(record, query),
        "phone": lambda query: _legacy_phone_lookup(record, query),
    }
    for name, queries in queries_by_kind.items():
        for query, expected in zip(queries, expected_peers, strict=True):
            if await cache.resolve_peer(query) != expected or await canonical_lookups[name](query) != expected:
                raise AssertionError(f"{name} peer lookup parity failed")
    indexed_ns = {
        name: await _median_lookup_ns(cache.resolve_peer, queries) for name, queries in queries_by_kind.items()
    }
    baseline_ns = {
        name: await _median_lookup_ns(canonical_lookups[name], queries) for name, queries in queries_by_kind.items()
    }
    if (
        storage.load_count != warm_wrapper_loads
        or backend.load_count != warm_backend_loads
        or cache.index_stats != warm_stats
    ):
        raise AssertionError(
            "warm peer lookups reloaded the cached wrapper/backend, rebuilt or visited the canonical tuple"
        )
    ratios = {name: baseline_ns[name] / indexed_ns[name] for name in indexed_ns}
    if check_timings and any(ratio < 20.0 for ratio in ratios.values()):
        raise AssertionError(f"peer cache warm lookup speed gate failed: {ratios}")
    combined_ratio = sum(baseline_ns.values()) / sum(indexed_ns.values())
    canonical_seen: set[int] = set()
    canonical_heap = _deep_size(entries, canonical_seen)
    incremental_index_heap = _deep_size(cache._index_bundle, canonical_seen)
    incremental_ratio = incremental_index_heap / canonical_heap
    total_ratio = (canonical_heap + incremental_index_heap) / canonical_heap
    if incremental_ratio >= 2.5:
        raise AssertionError(f"peer cache incremental heap gate failed: {incremental_ratio:.3f} >= 2.5")
    before_update = dict(cache.index_stats)
    update_started = time.perf_counter_ns()
    await cache.remember_raw_entities(
        types.User(id=selected[1].id, access_hash=9_999_999, username="updated-bench-user")
    )
    update_total_ns = time.perf_counter_ns() - update_started
    after_update = dict(cache.index_stats)
    if after_update["rebuilds"] != before_update["rebuilds"]:
        raise AssertionError("one-peer direct commit rebuilt the peer indexes")
    if after_update["incremental_reconciliations"] != before_update["incremental_reconciliations"] + 1:
        raise AssertionError("one-peer direct commit did not reconcile indexes incrementally")
    reconciliation_ns = after_update["incremental_reconciliation_ns"] - before_update["incremental_reconciliation_ns"]
    print(
        "peer_cache_10k: "
        f"cold_build_ms={cold_ns / 1_000_000:.3f} entries={len(entries)} "
        f"cached_wrapper_loads={warm_wrapper_loads} backend_loads={warm_backend_loads} "
        f"rebuilds={warm_stats['rebuilds']} "
        f"canonical_tuple_visits={warm_stats['canonical_tuple_visits']}"
    )
    for name in ("kind", "numeric", "username", "phone"):
        print(
            f"peer_cache_10k_{name}: indexed_ns={indexed_ns[name]:.1f} "
            f"canonical_scan_ns={baseline_ns[name]:.1f} speedup={ratios[name]:.2f}x"
        )
    print(f"peer_cache_10k_combined: speedup={combined_ratio:.2f}x")
    print(
        "peer_cache_10k_heap: "
        f"canonical_bytes={canonical_heap} incremental_index_bytes={incremental_index_heap} "
        f"incremental_ratio={incremental_ratio:.3f} total_ratio={total_ratio:.3f}"
    )
    print(
        "peer_cache_10k_update: "
        f"end_to_end_ms={update_total_ns / 1_000_000:.3f} "
        f"index_reconciliation_us={reconciliation_ns / 1_000:.3f} "
        f"rebuild_delta={after_update['rebuilds'] - before_update['rebuilds']}"
    )


def _peer_entries_10k() -> tuple[PeerCacheEntry, ...]:
    """Create a deterministic 10,000-entry mixture of synthetic users, chats and channels."""
    entries: list[PeerCacheEntry] = []
    now = datetime.now(UTC)
    for index in range(10_000):
        peer_id = index // 3 + 1
        variant = index % 3
        if variant == 0:
            entries.append(
                PeerCacheEntry(
                    id=peer_id,
                    kind="user",
                    access_hash=1_000_000 + index,
                    username=f"bench_user_{index}",
                    phone=f"+1202{index:07d}",
                    updated_at=now,
                    raw={"usernames": [f"bench_alt_{index}"], "first_name": "Benchmark"},
                )
            )
        elif variant == 1:
            entries.append(PeerCacheEntry(id=peer_id, kind="chat", raw={"title": f"Chat {index}"}))
        else:
            entries.append(
                PeerCacheEntry(
                    id=peer_id,
                    kind="channel",
                    access_hash=2_000_000 + index,
                    username=f"bench_channel_{index}",
                    updated_at=now,
                    raw={"usernames": [f"bench_channel_alt_{index}"], "title": f"Channel {index}"},
                )
            )
    return tuple(entries)


async def _median_lookup_ns(
    lookup: Callable[[Any], Awaitable[object]], queries: tuple[Any, ...], *, runs: int = 7, repeats: int = 40
) -> float:
    """Return the median nanoseconds per awaited lookup across fixed runs and repeats.

    Args:
        lookup: Awaitable lookup implementation under comparison.
        queries: Fixed queries issued in order during each repeated run.
        runs: Number of independent timing runs; defaults to seven.
        repeats: Whole query-sequence repetitions per run; defaults to forty.
    """
    durations: list[float] = []
    count = len(queries) * repeats
    for _ in range(runs):
        started = time.perf_counter_ns()
        for _repeat in range(repeats):
            for query in queries:
                await lookup(query)
        durations.append((time.perf_counter_ns() - started) / count)
    return statistics.median(durations)


async def _legacy_kind_lookup(record: SessionRecord, query: Peer) -> Peer:
    """Perform the canonical linear kind-and-ID scan used as the peer-cache baseline.

    Args:
        record: Synthetic record whose canonical peer tuple is scanned.
        query: Kind-and-ID peer key selected from the generated entries.
    """
    entry = next(entry for entry in record.peers if entry.kind == query.kind and entry.id == query.id)
    return Peer(id=entry.id, kind=entry.kind, access_hash=entry.access_hash)


async def _legacy_numeric_lookup(record: SessionRecord, query: int) -> Peer:
    """Perform the legacy numeric peer lookup and fail when its known query is absent.

    Args:
        record: Synthetic record used by the legacy lookup helper.
        query: Numeric peer identifier known to be present in the generated data.
    """
    resolved = _resolve_numeric_peer_from_record(record, query)
    if resolved is None:
        raise AssertionError("legacy numeric benchmark query missed")
    return resolved


async def _legacy_username_lookup(record: SessionRecord, query: str) -> Peer | None:
    """Perform the legacy TTL-filtered username scan used as the benchmark baseline.

    Args:
        record: Synthetic record whose peer tuple is scanned.
        query: Username query normalized before comparison.
    """
    normalized = _normalize_username(query)
    if normalized is None:
        return None
    now = datetime.now(UTC)
    for entry in record.peers:
        if now - entry.updated_at > USERNAME_CACHE_TTL:
            continue
        if _entry_has_username(entry, normalized):
            return Peer(id=entry.id, kind=entry.kind, access_hash=entry.access_hash)
    return None


async def _legacy_phone_lookup(record: SessionRecord, query: str) -> Peer:
    """Perform the legacy normalized-phone linear scan used as the benchmark baseline.

    Args:
        record: Synthetic record whose peer tuple is scanned.
        query: Phone query normalized before comparison.
    """
    normalized = _normalize_phone(query)
    entry = next(entry for entry in record.peers if _normalize_phone(entry.phone) == normalized)
    return Peer(id=entry.id, kind=entry.kind, access_hash=entry.access_hash)


def _deep_size(value: object, seen: set[int]) -> int:
    """Estimate recursively reachable heap size while charging each object identity once.

    Args:
        value: Root object/subgraph whose Python heap footprint is estimated.
        seen: Mutable identity set shared across recursive visits to avoid double charging.
    """
    object_id = id(value)
    if object_id in seen:
        return 0
    seen.add(object_id)
    size = sys.getsizeof(value)
    if is_dataclass(value) and not isinstance(value, type):
        return size + sum(_deep_size(getattr(value, item.name), seen) for item in fields(value))
    if isinstance(value, Mapping):
        return size + sum(_deep_size(key, seen) + _deep_size(item, seen) for key, item in value.items())
    if isinstance(value, tuple | list | set | frozenset):
        return size + sum(_deep_size(item, seen) for item in value)
    attributes = getattr(value, "__dict__", None)
    if isinstance(attributes, Mapping):
        size += _deep_size(attributes, seen)
    return size


async def _noop_peer_invoke(request: object) -> object:
    """Fail if a synthetic peer-cache workload unexpectedly attempts an RPC.

    Args:
        request: Unexpected raw request proving the no-network benchmark boundary was crossed.
    """
    raise AssertionError(f"unexpected peer benchmark request: {type(request).__name__}")


def _benchmark_sender(*, max_pending_rpcs: int) -> MTProtoSender:
    """Create a loopback-only sender with deterministic in-memory MTProto state.

    The sender is never connected; its synthetic auth key is benchmark data, not a usable credential.

    Args:
        max_pending_rpcs: Local pending-slot capacity used by synthetic scheduler cases.
    """
    return MTProtoSender(
        ConnectionEndpoint("127.0.0.1", 443),
        TransportConfig(),
        MTProtoState(auth_key=bytes(range(256)), server_salt=1, session_id=2),
        max_pending_rpcs=max_pending_rpcs,
    )


async def _noop_invoke(request: object) -> object:
    """Fail if the synthetic update-dispatch workload unexpectedly attempts recovery RPCs.

    Args:
        request: Unexpected raw recovery request proving the synthetic boundary was crossed.
    """
    raise AssertionError(f"unexpected update recovery request: {type(request).__name__}")


if __name__ == "__main__":
    raise SystemExit(main())
