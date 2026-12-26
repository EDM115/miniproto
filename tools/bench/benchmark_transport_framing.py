"""Benchmark MTProto framing in memory or over simultaneous bidirectional TCP loopback.

Each mode uses the same pre-fed encoded stream and compares complete batches in
wall-clock milliseconds after three warmup batches. Native and legacy timing
orders alternate each round, while payload equality and end-of-stream checks
protect comparison validity. Results are not socket, network, latency, or
cross-platform benchmarks: event-loop implementation, extension build, CPU
state and adapter choice (especially ``--raw-native``) can change them.
``--check`` is a local acceptance threshold of 2x for every measured mode on the 72-byte production-adapter workload, not a universal performance guarantee.

Use ``--loopback`` to compare the current Python and native codecs through real stream sends and receives. Each side sends the requested number of frames. The clock includes concurrent tasks, framing, stream backpressure, socket I/O and payload verification, and excludes connection setup and teardown. For media packets start with ``--loopback --frames 32 --payload-bytes 524360``.
"""

from __future__ import annotations

import argparse
import asyncio
import importlib
import json
import statistics
import sys
import time
import zlib
from collections import deque
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Protocol

from miniproto import event_loop
from miniproto.config import TransportConfig, TransportMode
from miniproto.connection.framing import (
    NativeFrameCodec,
    PayloadFrame,
    PythonFrameCodec,
    _strip_padded_intermediate_padding,
    native_transport_available,
)
from miniproto.connection.transport import ConnectionEndpoint, StreamPair, StreamTransportBase

if __package__:
    from tools.bench.reporting import (
        build_benchmark_report,
        collect_environment,
        sample_statistics,
        write_benchmark_report,
    )
else:
    _reporting = importlib.import_module("reporting")
    build_benchmark_report = _reporting.build_benchmark_report
    collect_environment = _reporting.collect_environment
    sample_statistics = _reporting.sample_statistics
    write_benchmark_report = _reporting.write_benchmark_report

_SOCKET_READ_SIZE = 64 * 1024
_MODES: tuple[TransportMode, ...] = ("tcp_abridged", "tcp_intermediate", "tcp_padded_intermediate", "tcp_full")


class FramePump(Protocol):
    """Internal frame-decoder contract used by native and adapter benchmarks."""

    def feed_transport_data(self, data: bytes) -> Iterable[object]:
        """Accept a transport chunk and yield decoded framing events.

        Args:
            data: One raw transport chunk to feed into the frame decoder.
        """
        ...


@dataclass(frozen=True, slots=True)
class Result:
    """Per-batch native and legacy timing samples for one transport mode.

    Attributes:
        mode: Transport framing mode used for both compared implementations.
        native_ms: Retained native complete-batch durations in milliseconds.
        legacy_ms: Retained legacy complete-batch durations in milliseconds.
    """

    mode: str
    native_ms: tuple[float, ...]
    legacy_ms: tuple[float, ...]

    @property
    def native_median_ms(self) -> float:
        """Return the median native batch duration in milliseconds."""
        return statistics.median(self.native_ms)

    @property
    def legacy_median_ms(self) -> float:
        """Return the median legacy batch duration in milliseconds."""
        return statistics.median(self.legacy_ms)

    @property
    def speedup(self) -> float:
        """Return this run's legacy/native median ratio without generalizing it."""
        return self.legacy_median_ms / self.native_median_ms


def main() -> int:
    """Run validated frame-pump comparisons and emit their JSON report.

    ``--frames`` counts complete payloads per timed batch, ``--rounds`` supplies
    one sample per side per mode and durations are milliseconds per batch.
    ``--check`` fails below the project-local 2x target; invalid input, missing
    native transport support or decoding mismatch also fails rather than
    reporting an incomparable result.
    """
    parser = argparse.ArgumentParser(
        description="Compare the native frame pump with legacy in-memory reads or the Python codec over TCP loopback"
    )
    parser.add_argument(
        "--frames", type=int, default=4096, help="transport frames processed per timed round; defaults to 4096"
    )
    parser.add_argument(
        "--payload-bytes",
        type=int,
        default=72,
        help="encrypted-frame payload bytes; must be at least 40 and congruent to 8 modulo 16",
    )
    parser.add_argument(
        "--rounds", type=int, default=10, help="timed samples collected per implementation; defaults to 10"
    )
    parser.add_argument(
        "--mode",
        choices=("smoke", "full"),
        default="full",
        help="workload size; smoke caps frames at 1024 and rounds at 3 while full uses the supplied values",
    )
    parser.add_argument(
        "--raw-native", action="store_true", help="diagnose the Rust/PyO3 boundary without adapter objects"
    )
    parser.add_argument(
        "--loopback",
        action="store_true",
        help="time concurrent native and Python TCP sends and receives in separate runs, with --frames packets in each direction",
    )
    parser.add_argument("--json", type=Path, help="write the normalized report to this path")
    parser.add_argument(
        "--check",
        action="store_true",
        help="require 2x in every mode for 72-byte payloads through the production adapter, other sizes or --raw-native are diagnostic and cannot pass a check",
    )
    args = parser.parse_args()
    if args.loopback and (args.check or args.raw_native):
        parser.error("--check and --raw-native apply only to the in-memory decoder workload")
    if not native_transport_available():
        raise RuntimeError("native transport frame codec is unavailable")
    if args.payload_bytes < 40 or args.payload_bytes % 16 != 8:
        raise ValueError("payload-bytes must be at least 40 and congruent to 8 modulo 16")
    if args.frames <= 0 or args.rounds <= 0:
        raise ValueError("frames and rounds must be positive")
    if args.mode == "smoke":
        args.frames = min(args.frames, 1024)
        args.rounds = min(args.rounds, 3)

    payload = b"x" * args.payload_bytes
    if args.loopback:
        rows, backend = event_loop.run(_benchmark_loopback(payload, frames=args.frames, rounds=args.rounds))
        environment = collect_environment()
        environment["event_loop"]["running_backend"] = backend
        report = build_benchmark_report(
            benchmark="transport_loopback",
            mode=args.mode,
            warmup=1,
            samples=tuple(duration for row in rows for duration in row["native_ms"]),
            unit="ms",
            configuration={
                "frames_per_direction": args.frames,
                "payload_bytes": args.payload_bytes,
                "rounds": args.rounds,
                "directions": 2,
                "includes": "concurrent send, receive, framing, socket I/O and payload validation",
                "excludes": "connection setup, teardown, MTProto encryption and RPC dispatch",
            },
            environment=environment,
            throughput={"unit": "frames_per_second", "directions": 2},
            results=rows,
        )
        return _publish_report(report, args.json)
    results, loop_backend = event_loop.run(
        _benchmark_all(payload, frames=args.frames, rounds=args.rounds, raw_native=args.raw_native)
    )
    environment = collect_environment()
    environment["event_loop"]["running_backend"] = loop_backend
    check = {
        "enabled": args.check,
        "target_speedup": 2.0,
        "eligible": args.payload_bytes == 72 and not args.raw_native,
        "workload": "72-byte frames through the production adapter in every supported TCP mode",
    }
    failures = []
    if args.check and not check["eligible"]:
        failures.append(
            {
                "type": "BenchmarkConfigurationError",
                "message": "the transport speed target requires 72-byte payloads through the production adapter",
            }
        )
    elif args.check:
        below_target = tuple(result for result in results if result.speedup < 2.0)
        if below_target:
            rendered = ", ".join(f"{result.mode}={result.speedup:.2f}x" for result in below_target)
            failures.append(
                {
                    "type": "PerformanceThresholdError",
                    "message": f"native socket frame pump missed the 2x target: {rendered}",
                }
            )
    mode_results = [
        {
            "name": result.mode,
            "legacy_max_batch_ms": max(result.legacy_ms),
            "native_median_ms": result.native_median_ms,
            "native_max_batch_ms": max(result.native_ms),
            "native_ms": list(result.native_ms),
            "native_statistics_ms": sample_statistics(result.native_ms),
            "native_frames_per_second": args.frames / max(result.native_median_ms / 1000, 1e-9),
            "legacy_median_ms": result.legacy_median_ms,
            "legacy_ms": list(result.legacy_ms),
            "legacy_statistics_ms": sample_statistics(result.legacy_ms),
            "legacy_frames_per_second": args.frames / max(result.legacy_median_ms / 1000, 1e-9),
            "speedup": result.speedup,
        }
        for result in results
    ]
    report = build_benchmark_report(
        benchmark="transport_frame_pump",
        mode=args.mode,
        warmup=3,
        samples=tuple(duration for result in results for duration in result.native_ms),
        unit="ms",
        configuration={
            "frames": args.frames,
            "payload_bytes": args.payload_bytes,
            "rounds": args.rounds,
            "raw_native": args.raw_native,
            "check": check,
        },
        environment=environment,
        throughput={"unit": "frames_per_second"},
        failures=failures,
        results=mode_results,
    )
    _publish_report(report, args.json)
    if failures:
        raise RuntimeError(failures[0]["message"])
    return 0


def _publish_report(report: dict[str, Any], destination: Path | None) -> int:
    """Print a normalized benchmark report and optionally persist the same measurements

    Args:
        report: Completed timing report, including any threshold failures.
        destination: Optional JSON output file.
    """
    json.dump(report, sys.stdout, indent=2)
    print()
    if destination is not None:
        write_benchmark_report(destination, report)
    return 0


async def _benchmark_loopback(payload: bytes, *, frames: int, rounds: int) -> tuple[list[dict[str, Any]], str]:
    """Alternate Python and native full-duplex batches after one warmup for each framing mode

    Args:
        payload: Fixed-size packet used on alternating sends.
        frames: Number of application packets per direction in each batch.
        rounds: Number of timed samples to collect per codec and mode.
    """
    packets = (payload, b"y" * len(payload))
    rows = []
    for mode in _MODES:
        durations: dict[str, list[float]] = {"native": [], "python": []}
        config = TransportConfig(mode=mode, max_payload_size=len(payload))
        for index in range(-1, rounds):
            order = ("native", "python") if index % 2 == 0 else ("python", "native")
            for name in order:
                codec = NativeFrameCodec if name == "native" else PythonFrameCodec
                elapsed = await _loopback_batch(config, codec, packets, frames)
                if index >= 0:
                    durations[name].append(elapsed)
        row: dict[str, Any] = {"name": mode}
        for name, samples in durations.items():
            row[f"{name}_ms"] = samples
            row[f"{name}_statistics_ms"] = sample_statistics(samples)
            row[f"{name}_frames_per_second"] = 2 * frames * 1000 / max(statistics.median(samples), 1e-9)
        row["speedup"] = row["native_frames_per_second"] / row["python_frames_per_second"]
        rows.append(row)
    loop = type(asyncio.get_running_loop())
    return rows, f"{loop.__module__}.{loop.__name__}"


async def _loopback_batch(
    config: TransportConfig,
    codec: type[NativeFrameCodec] | type[PythonFrameCodec],
    packets: tuple[bytes, bytes],
    frames: int,
) -> float:
    """Measure simultaneous transfers on both ends of a fresh local TCP connection in milliseconds

    Args:
        config: Common framing mode, limits and deadlines on both endpoints.
        codec: Backend installed on both endpoints before transferring any packets.
        packets: Two distinct packet bodies used to detect out-of-order delivery.
        frames: Exact number of packets to send and verify in each direction.
    """
    accepted: asyncio.Future[StreamPair] = asyncio.get_running_loop().create_future()

    def accept(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        """Hand the accepted half of the single benchmark connection to the server transport

        Args:
            reader: Local server's readable stream.
            writer: Local server's writable stream.
        """
        accepted.set_result((reader, writer))

    async def connect(endpoint: ConnectionEndpoint, settings: TransportConfig) -> StreamPair:
        """Return the server half of the already connected socket pair

        Args:
            endpoint: Loopback address passed by the stream transport.
            settings: Connection parameters already applied on the client side.
        """
        return await accepted

    async def send(transport: StreamTransportBase, first: int) -> None:
        """Send a burst of alternating payloads over the connected stream

        Args:
            transport: Endpoint responsible for writing the frames.
            first: Index of the first payload in this direction.
        """
        for index in range(frames):
            await transport.send(packets[(index + first) % 2])

    async def receive(transport: StreamTransportBase, first: int) -> None:
        """Verify every delivered payload against the peer's alternating pattern

        Args:
            transport: Endpoint responsible for reading frames.
            first: Index of the first expected payload in this direction.
        """
        for index in range(frames):
            if await transport.recv() != packets[(index + first) % 2]:
                raise AssertionError("loopback received an unexpected packet")

    async with await asyncio.start_server(accept, "127.0.0.1", 0) as listener:
        endpoint = ConnectionEndpoint(*listener.sockets[0].getsockname()[:2])
        client = StreamTransportBase(endpoint, config)
        server = StreamTransportBase(endpoint, config, connector=connect, server_side=True)
        try:
            await client.connect()
            await server.connect()
            client._frame_codec = codec(config.mode, max_payload_size=config.max_payload_size)
            server._frame_codec = codec(config.mode, max_payload_size=config.max_payload_size, server_side=True)
            started = time.perf_counter()
            async with asyncio.TaskGroup() as tasks:
                tasks.create_task(send(client, 0))
                tasks.create_task(receive(server, 0))
                tasks.create_task(send(server, 1))
                tasks.create_task(receive(client, 1))
            elapsed = (time.perf_counter() - started) * 1000
            if client._frame_events or server._frame_events:
                raise AssertionError("loopback left extra decoded frames")
            return elapsed
        finally:
            await asyncio.gather(client.close(), server.close())


async def _benchmark_all(
    payload: bytes, *, frames: int, rounds: int, raw_native: bool
) -> tuple[tuple[Result, ...], str]:
    """Benchmark each supported mode and return its running event-loop identity.

    Args:
        payload: Fixed decoded payload bytes placed in every test frame.
        frames: Positive number of payload frames per timed batch.
        rounds: Positive number of retained samples per side and mode.
        raw_native: Whether to benchmark the Rust/PyO3 codec directly.
    """
    return (
        tuple(
            [
                await _benchmark_mode(mode, payload, frames=frames, rounds=rounds, raw_native=raw_native)
                for mode in _MODES
            ]
        ),
        f"{type(asyncio.get_running_loop()).__module__}.{type(asyncio.get_running_loop()).__name__}",
    )


async def _benchmark_mode(mode: str, payload: bytes, *, frames: int, rounds: int, raw_native: bool) -> Result:
    """Warm and interleave native/legacy batches for one fixed framing mode.

    Args:
        mode: Supported TCP framing mode to encode and decode.
        payload: Fixed decoded payload bytes in every frame.
        frames: Positive number of frames in each complete batch.
        rounds: Positive number of retained samples per implementation.
        raw_native: Whether to bypass the adapter and construct Rust codec directly.
    """
    stream = _legacy_encoded_stream(mode, payload, frames)

    def new_decoder() -> FramePump:
        """Start each batch at sequence zero, excluding connection setup from the timing"""
        if raw_native:
            return importlib.import_module("miniproto._native").TransportCodec(mode, len(payload), False)
        return NativeFrameCodec(mode, max_payload_size=len(payload))

    for _ in range(3):
        await _decode_native(new_decoder(), _prefed_reader(stream), frames, payload)
        await _decode_legacy(mode, _prefed_reader(stream), frames, payload)
    native_durations: list[float] = []
    legacy_durations: list[float] = []
    for index in range(rounds):
        order = ("native", "legacy") if index % 2 == 0 else ("legacy", "native")
        native = new_decoder()
        for implementation in order:
            reader = _prefed_reader(stream)
            started = time.perf_counter()
            if implementation == "native":
                await _decode_native(native, reader, frames, payload)
                native_durations.append((time.perf_counter() - started) * 1000)
            else:
                await _decode_legacy(mode, reader, frames, payload)
                legacy_durations.append((time.perf_counter() - started) * 1000)
    return Result(mode=mode, native_ms=tuple(native_durations), legacy_ms=tuple(legacy_durations))


async def _decode_native(codec: FramePump, reader: asyncio.StreamReader, frames: int, payload: bytes) -> None:
    """Decode every native event and reject mismatch, EOF or leftovers.

    Args:
        codec: Native codec or adapter that accepts transport data chunks.
        reader: EOF-terminated in-memory stream containing the encoded batch.
        frames: Exact number of payload events required.
        payload: Expected decoded payload for each event.
    """
    events: deque[object] = deque()
    for _ in range(frames):
        while not events:
            chunk = await reader.read(_SOCKET_READ_SIZE)
            if not chunk:
                raise AssertionError("native frame pump reached EOF before decoding every frame")
            events.extend(codec.feed_transport_data(chunk))
        if _payload_from_event(events.popleft()) != payload:
            raise AssertionError("native frame pump benchmark decoded different output")
    if events or await reader.read(1):
        raise AssertionError("native frame pump benchmark left unread output")


async def _decode_legacy(mode: str, reader: asyncio.StreamReader, frames: int, payload: bytes) -> None:
    """Decode every legacy-framed payload and reject mismatch or leftovers.

    Args:
        mode: TCP framing mode that selects legacy header decoding.
        reader: EOF-terminated in-memory stream containing the encoded batch.
        frames: Exact number of payloads required.
        payload: Expected decoded payload for every frame.
    """
    for sequence in range(frames):
        if mode == "tcp_abridged":
            decoded = await _read_legacy_abridged(reader)
        elif mode == "tcp_full":
            header = await reader.readexactly(8)
            size = int.from_bytes(header[:4], "little")
            if size != len(payload) + 12 or int.from_bytes(header[4:], "little") != sequence:
                raise AssertionError("incorrect full transport length or sequence number")
            decoded = await reader.readexactly(size - 12)
            checksum = int.from_bytes(await reader.readexactly(4), "little")
            if zlib.crc32(decoded, zlib.crc32(header)) != checksum:
                raise AssertionError("incorrect full transport checksum")
        else:
            length = int.from_bytes(await reader.readexactly(4), "little", signed=True)
            if length < 0:
                raise AssertionError("legacy benchmark unexpectedly decoded a transport error")
            decoded = await reader.readexactly(length)
            if mode == "tcp_padded_intermediate":
                decoded = _strip_padded_intermediate_padding(decoded, len(payload))
        if decoded != payload:
            raise AssertionError("legacy transport benchmark decoded different output")
    if await reader.read(1):
        raise AssertionError("legacy transport benchmark left unread output")


async def _read_legacy_abridged(reader: asyncio.StreamReader) -> bytes:
    """Read one abridged legacy frame, including its short or extended header.

    Args:
        reader: Stream positioned at an abridged frame header.
    """
    first = await reader.readexactly(1)
    if first[0] < 0x7F:
        payload_length = first[0] * 4
        prefix = await reader.readexactly(3) if payload_length >= 3 else b""
        return prefix + await reader.readexactly(payload_length - len(prefix))
    words = int.from_bytes(await reader.readexactly(3), "little")
    return await reader.readexactly(words * 4)


def _legacy_encoded_stream(mode: str, payload: bytes, frames: int) -> bytes:
    """Build the deterministic pre-fed legacy byte stream for a timed batch.

    Args:
        mode: TCP framing mode whose header encoding is used.
        payload: Bytes placed in every frame.
        frames: Number of repeated header-and-payload frames to produce.
    """
    if mode == "tcp_full":
        stream = bytearray()
        length = (len(payload) + 12).to_bytes(4, "little")
        for sequence in range(frames):
            header = length + sequence.to_bytes(4, "little")
            stream.extend(header)
            stream.extend(payload)
            stream.extend(zlib.crc32(payload, zlib.crc32(header)).to_bytes(4, "little"))
        return bytes(stream)
    if mode == "tcp_padded_intermediate":
        padding = bytes(range(15))
        variants = [(len(payload) + size).to_bytes(4, "little") + payload + padding[:size] for size in range(16)]
        cycles, tail = divmod(frames, len(variants))
        return b"".join(variants) * cycles + b"".join(variants[:tail])
    if mode == "tcp_abridged":
        words = len(payload) // 4
        if len(payload) % 4:
            raise ValueError("abridged benchmark payload must be divisible by four")
        header = bytes([words]) if words < 0x7F else b"\x7f" + words.to_bytes(3, "little")
    else:
        header = len(payload).to_bytes(4, "little", signed=True)
    return (header + payload) * frames


def _prefed_reader(stream: bytes) -> asyncio.StreamReader:
    """Return an EOF-terminated in-memory reader sized for the fixed stream.

    Args:
        stream: Complete encoded batch bytes to pre-feed before EOF.
    """
    reader = asyncio.StreamReader(limit=max(_SOCKET_READ_SIZE * 2, len(stream)))
    reader.feed_data(stream)
    reader.feed_eof()
    return reader


def _payload_from_event(event: object) -> bytes:
    """Extract one payload shape accepted from the native framing boundary.

    Args:
        event: Decoder event expected to carry one payload in a supported shape.
    """
    if isinstance(event, bytes):
        return event
    if isinstance(event, PayloadFrame):
        return event.payload
    if isinstance(event, tuple) and len(event) == 4 and event[0] == 0 and isinstance(event[1], bytes):
        return event[1]
    raise AssertionError("native frame pump benchmark decoded a non-payload event")


if __name__ == "__main__":
    raise SystemExit(main())
