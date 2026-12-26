"""Compare inline and parallel MTProto media envelopes with independent encrypted loopback responders.

Each lane owns one TCP connection and one server process. Both dispatch modes use the same generated request, complete reply decoding, ACK handling and byte verification. The timer excludes startup, warmup, disk I/O, high-level file scheduling and any contact with Telegram. Client process CPU includes executor threads and excludes servers.
With --responsiveness a separate batch measures a one-millisecond timer and concurrent updates.getState round trips on a dedicated connection while transferring the same file parts. Percentiles use the nearest rank, including small samples.
With --memory each timing is followed by a separate verified batch tracing client Python allocations. Live and peak bytes exclude allocations made before the batch, native heaps invisible to tracemalloc and the server processes.
"""

from __future__ import annotations

import argparse
import asyncio
import gc
import json
import math
import statistics
import sys
import time
import tracemalloc
from contextlib import AsyncExitStack, asynccontextmanager
from pathlib import Path

from miniproto import TransportConfig, event_loop
from miniproto.connection.sender import MTProtoSender, _EnvelopeWorkers
from miniproto.connection.transport import ConnectionEndpoint
from miniproto.crypto.native import native_available
from miniproto.mtproto.codec import RpcResult
from miniproto.mtproto.state import MTProtoState
from miniproto.raw import functions, types
from tools.bench.fake_mtproto import FakeMTProtoServer, benchmark_service_reply

_KEY = bytes(range(256))
_CONFIG = TransportConfig(mode="tcp_intermediate")
_SIZE = 512 * 1024
_DATA = bytes(range(256)) * (_SIZE // 256)
_DOWNLOAD = functions.UploadGetFile(
    location=types.InputDocumentFileLocation(id=1, access_hash=2, file_reference=b"", thumb_size=""),
    offset=0,
    limit=_SIZE,
)
_UPLOAD = functions.UploadSaveBigFilePart(file_id=3, file_part=4, file_total_parts=1024, bytes=_DATA)
_RESULT = types.UploadFile(type=types.StorageFileUnknown(), mtime=1, bytes=_DATA)
_TRUE = types.BoolTrue().serialize()
_PROBE = functions.UpdatesGetState()
_PROBE_RESULT = types.UpdatesState(pts=42, qts=2, date=1000, seq=7, unread_count=1)


async def _serve() -> None:
    """Serve one isolated loopback lane until the parent closes standard input"""
    replies = {
        _DOWNLOAD.serialize(): _RESULT.serialize(),
        _UPLOAD.serialize(): _TRUE,
        _PROBE.serialize(): _PROBE_RESULT.serialize(),
    }

    def handle(message):
        """Return the precomputed reply only for a matching serialized file request

        Args:
            message: Decoded request envelope with its assigned message ID.
        """
        if message.seq_no % 2 == 0:
            return benchmark_service_reply(message)
        return RpcResult(message.msg_id, replies[bytes(message.body)])

    async with FakeMTProtoServer(_KEY, _CONFIG, handle) as server:
        print(server.endpoint.port, flush=True)
        await asyncio.to_thread(sys.stdin.readline)
        if server.errors:
            raise server.errors[0]


@asynccontextmanager
async def _lane():
    """Start an independent server process and close both ends after timing the lane"""
    process = await asyncio.create_subprocess_exec(
        sys.executable,
        "-m",
        "tools.bench.benchmark_media_envelopes",
        "--serve",
        stdin=asyncio.subprocess.PIPE,
        stdout=asyncio.subprocess.PIPE,
    )
    assert process.stdin and process.stdout
    try:
        port = int(await asyncio.wait_for(process.stdout.readline(), 30))
        endpoint = ConnectionEndpoint("127.0.0.1", port)
        sender = MTProtoSender(endpoint, _CONFIG, MTProtoState(auth_key=_KEY, server_salt=0x1111222233334444))
        await sender.connect()
        try:
            yield sender
        finally:
            await sender.disconnect()
    finally:
        process.stdin.close()
        try:
            status = await asyncio.wait_for(process.wait(), 10)
        except TimeoutError:
            process.kill()
            await process.wait()
            raise
        if status:
            raise RuntimeError(f"loopback server exited with status {status}")


async def _transfer(sender: MTProtoSender, download: bool, parts: int) -> None:
    """Send typed file RPCs serially and verify each complete response

    Args:
        sender: Connection instance associated with this operation.
        download: Issue download requests when true and upload requests otherwise.
        parts: File parts per sequential request stream.
    """
    query = _DOWNLOAD if download else _UPLOAD
    for _ in range(parts):
        result = await sender.request(query, request_timeout=15)
        if not isinstance(result, bytes | memoryview):
            raise TypeError("expected a serialized file reply")
        if download:
            if types.UploadFile.deserialize(result) != _RESULT:
                raise ValueError("download payload mismatch")
        elif result != _TRUE:
            raise ValueError("upload was not accepted")


async def _responsiveness(
    senders: list[MTProtoSender], probe: MTProtoSender, *, download: bool, width: int, parts: int
) -> dict[str, float]:
    """Sample scheduling delays and verified small RPCs during a separate warm transfer

    Args:
        senders: Encrypted media connections configured for this dispatch mode.
        probe: Separate connection to an independent loopback server process.
        download: Choose download responses or upload requests.
        width: Concurrent transfers per lane.
        parts: Parts sent by each concurrent transfer per repetition.
    """
    delays: list[float] = []
    calls: list[float] = []
    done = False

    async def timer() -> None:
        """Measure lateness relative to each requested one-millisecond sleep"""
        while not done:
            target = time.perf_counter() + 0.001
            await asyncio.sleep(0.001)
            delays.append(max(0.0, time.perf_counter() - target) * 1000)

    async def small_rpc() -> None:
        """Measure round trips, including result decoding and a one-millisecond gap between requests"""
        while not done:
            start = time.perf_counter()
            result = await probe.request(_PROBE, request_timeout=15)
            if not isinstance(result, bytes | memoryview) or types.UpdatesState.deserialize(result) != _PROBE_RESULT:
                raise ValueError("responsiveness probe returned an unexpected result")
            calls.append((time.perf_counter() - start) * 1000)
            await asyncio.sleep(0.001)

    async with asyncio.TaskGroup() as group:
        group.create_task(timer())
        group.create_task(small_rpc())
        try:
            while len(delays) < 100 or len(calls) < 100:
                await asyncio.gather(*(_transfer(sender, download, parts) for sender in senders for _ in range(width)))
        finally:
            done = True
    stats: dict[str, float] = {}
    for name, durations in (("timer_lag", delays), ("small_rpc", calls)):
        ordered = sorted(durations)
        stats[f"{name}_samples"] = len(ordered)
        stats[f"{name}_p50_ms"] = statistics.median(ordered)
        stats[f"{name}_p99_ms"] = ordered[math.ceil(0.99 * len(ordered)) - 1]
    return stats


async def _measure(
    senders: list[MTProtoSender],
    *,
    download: bool,
    width: int,
    parts: int,
    workers: int,
    memory: bool = False,
    probe: MTProtoSender | None = None,
) -> dict[str, float]:
    """Time a warmed set of parallel file requests including client serialization and validation

    Args:
        senders: Independent, already-connected loopback lanes.
        download: Issue download requests when true and upload requests otherwise.
        width: Concurrent request streams per lane.
        parts: File parts per sequential request stream.
        workers: Bound on executor submissions, with zero selecting inline processing.
        memory: Run an additional untimed batch with Python allocation tracing enabled.
        probe: Optional connection to measure small RPCs and scheduling delays in a separate batch.
    """
    shared = _EnvelopeWorkers.for_client(workers)
    for sender in senders:
        sender._envelope_workers = shared

    async def batch(count: int):
        """Run the same number of transfers on each independent sender

        Args:
            count: Number of file parts per request stream in this batch.
        """
        await asyncio.gather(*(_transfer(sender, download, count) for sender in senders for _ in range(width)))

    await batch(3)
    started = time.perf_counter()
    cpu_start = time.process_time()
    await batch(parts)
    cpu = time.process_time() - cpu_start
    elapsed = time.perf_counter() - started
    result = {
        "mib_s": len(senders) * width * parts * _SIZE / 2**20 / elapsed,
        "seconds": elapsed,
        "client_cpu_seconds": cpu,
    }
    if memory:
        # Release warmup garbage before tracing and keep normal garbage collection during the measured transfer
        await asyncio.sleep(0)
        gc.collect()
        already_tracing = tracemalloc.is_tracing()
        if not already_tracing:
            tracemalloc.start()
        try:
            baseline = tracemalloc.get_traced_memory()[0]
            tracemalloc.reset_peak()
            await batch(parts)
            await asyncio.sleep(0)
            live, peak = tracemalloc.get_traced_memory()
            result.update(traced_live_bytes=live - baseline, traced_peak_bytes=peak - baseline)
        finally:
            if not already_tracing:
                tracemalloc.stop()
    if probe is not None:
        result.update(await _responsiveness(senders, probe, download=download, width=width, parts=parts))
    if any(sender.sender_state.pending_count for sender in senders):
        raise RuntimeError("unresolved media requests")
    return result


async def _run(args: argparse.Namespace) -> None:
    """Alternate execution order to compare inline and worker dispatch for every lane count

    Args:
        args: Parsed lane counts, sample sizes, worker limit and output options.
    """
    if not native_available():
        raise RuntimeError("build the release extension before comparing worker dispatch")
    results = []
    async with AsyncExitStack() as stack:
        senders = [await stack.enter_async_context(_lane()) for _ in range(max(args.lanes))]
        probe = await stack.enter_async_context(_lane()) if args.responsiveness else None
        if probe is not None:
            await probe.request(_PROBE, request_timeout=15)
        for lanes in args.lanes:
            for download in (True, False):
                width = args.width or (3 if download else 4)
                direction = "download" if download else "upload"
                samples: dict[int, list[dict[str, float]]] = {0: [], args.workers: []}
                for index in range(args.rounds):
                    for workers in (0, args.workers) if index % 2 == 0 else (args.workers, 0):
                        row = await _measure(
                            senders[:lanes],
                            download=download,
                            width=width,
                            parts=args.parts,
                            workers=workers,
                            memory=args.memory,
                            probe=probe,
                        )
                        samples[workers].append(row)
                        results.append(
                            {"lanes": lanes, "direction": direction, "width": width, "workers": workers, **row}
                        )
                for workers, rows in samples.items():
                    median = statistics.median(r["mib_s"] for r in rows)
                    cores = statistics.median(r["client_cpu_seconds"] / r["seconds"] for r in rows)
                    memory = ""
                    if args.memory:
                        peak = statistics.median(r["traced_peak_bytes"] for r in rows)
                        live = statistics.median(r["traced_live_bytes"] for r in rows)
                        memory = f" traced_peak={peak / 2**20:.2f} MiB traced_live={live / 2**20:.2f} MiB"
                    latency = ""
                    if probe is not None:
                        lag = statistics.median(r["timer_lag_p99_ms"] for r in rows)
                        rpc = statistics.median(r["small_rpc_p99_ms"] for r in rows)
                        latency = f" timer_lag_p99={lag:.3f} ms small_rpc_p99={rpc:.3f} ms"
                    print(
                        f"{direction} {lanes}x{width} workers={workers} median={median:.1f} MiB/s client_cores={cores:.2f}{memory}{latency}",
                        flush=True,
                    )
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        report = {
            "python": sys.version,
            "loop": type(asyncio.get_running_loop()).__module__,
            "part_bytes": _SIZE,
            "parts_per_worker": args.parts,
            "warmup_parts_per_worker": 3,
            "separate_memory_batch": args.memory,
            "separate_responsiveness_batch": args.responsiveness,
            "samples": results,
        }
        args.json.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    """Parse the benchmark configuration and select the client or loopback server role"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--serve",
        action="store_true",
        help="run a single loopback peer until standard input closes, for benchmark subprocesses",
    )
    parser.add_argument(
        "--lanes",
        nargs="+",
        type=int,
        default=[1, 2, 4],
        help="independent connection counts to compare, default 1, 2 and 4",
    )
    parser.add_argument("--width", type=int, help="outstanding requests per lane, default 3 down and 4 up")
    parser.add_argument("--parts", type=int, default=32, help="measured parts per concurrent requester")
    parser.add_argument("--rounds", type=int, default=6, help="timed rounds per direction and dispatch mode, default 6")
    parser.add_argument(
        "--memory",
        action="store_true",
        help="repeat each sample separately to trace peak and remaining client Python allocations",
    )
    parser.add_argument(
        "--responsiveness",
        action="store_true",
        help="measure 100 or more timer and control-RPC samples during a separate batch per mode",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=4,
        help="concurrent worker submissions to compare with inline encoding, default 4",
    )
    parser.add_argument("--json", type=Path, help="write the parameters and every timing sample to this JSON file")
    args = parser.parse_args()
    if min(*args.lanes, args.parts, args.rounds, args.workers, args.width if args.width is not None else 1) < 1:
        parser.error("counts must be positive")
    event_loop.run(_serve() if args.serve else _run(args))


if __name__ == "__main__":
    main()
