"""Benchmark a parity-checked generated TL serialization/deserialization mix.

Native and fallback runs perform the same constructor workload over a fixed
payload, with three warmup batches and alternating timing order. Durations are
milliseconds per complete batch; throughput derives from that median and the
configured batch iteration count. Native availability is required because this
is an implementation comparison. ``--check`` applies the local 1.5x
representative-mix threshold only; platform, interpreter, extension, payload,
and system state variation prevent generalized speed claims.

The optional breakdown times individual public operations with standard dispatch and with both generated and primitive native paths disabled. For integer vectors it also calls the extension directly. Python allocation peaks are measured separately with tracemalloc and exclude Rust allocations.
"""

from __future__ import annotations

import argparse
import importlib
import json
import statistics
import struct
import time
import tracemalloc
from collections.abc import Callable
from dataclasses import dataclass
from functools import partial
from pathlib import Path
from typing import Any, cast

from miniproto.crypto import native
from miniproto.raw import functions, types
from miniproto.tl import VECTOR_CONSTRUCTOR_ID, decode_object, decode_vector, encode_vector, fast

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


@dataclass(frozen=True, slots=True)
class Result:
    """Per-batch native and fallback timing samples for the generated TL mix.

    Attributes:
        native_ms: Retained native complete-batch durations in milliseconds.
        fallback_ms: Retained fallback complete-batch durations in milliseconds.
    """

    native_ms: tuple[float, ...]
    fallback_ms: tuple[float, ...]

    @property
    def native_median_ms(self) -> float:
        """Return the median native batch duration in milliseconds."""
        return statistics.median(self.native_ms)

    @property
    def fallback_median_ms(self) -> float:
        """Return the median fallback batch duration in milliseconds."""
        return statistics.median(self.fallback_ms)

    @property
    def speedup(self) -> float:
        """Return this run's fallback/native median ratio without generalizing it."""
        return self.fallback_median_ms / self.native_median_ms


def main() -> int:
    """Run the generated TL mix and emit a normalized JSON comparison report.

    ``--iterations`` is complete mix executions per timed batch and ``--rounds``
    retains one native and fallback batch sample each. A missing native fast path,
    non-positive sizing input, parity failure or a failed ``--check`` threshold
    raises instead of silently changing the comparison.
    """
    parser = argparse.ArgumentParser(description="Benchmark the generated Rust TL hot-constructor mix")
    parser.add_argument(
        "--iterations",
        type=int,
        default=32,
        help="complete four-operation constructor mixes per timed round; defaults to 32",
    )
    parser.add_argument(
        "--payload-bytes", type=int, default=256 * 1024, help="bytes in the benchmark payload field; defaults to 262144"
    )
    parser.add_argument(
        "--rounds", type=int, default=10, help="timed samples collected per implementation; defaults to 10"
    )
    parser.add_argument(
        "--mode",
        choices=("smoke", "full"),
        default="full",
        help="workload size; smoke caps iterations at 8, payload at 64 KiB and rounds at 3 while full uses the supplied values",
    )
    parser.add_argument("--json", type=Path, help="write the normalized report to this path")
    parser.add_argument(
        "--breakdown",
        action="store_true",
        help="also measure individual RPC, upload and integer vector operations with standard dispatch, Python fallback and direct vector bindings",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="require 1.5x for the 64 KiB release or 256 KiB full mix, other payload sizes are diagnostic and cannot pass a check",
    )
    args = parser.parse_args()
    if not fast.native_fast_paths_available():
        raise RuntimeError("native generated TL fast paths are unavailable")
    if args.iterations <= 0 or args.payload_bytes <= 0 or args.rounds <= 0:
        raise ValueError("iterations, payload-bytes and rounds must be positive")
    if args.mode == "smoke":
        args.iterations = min(args.iterations, 8)
        args.payload_bytes = min(args.payload_bytes, 64 * 1024)
        args.rounds = min(args.rounds, 3)

    result = _benchmark(iterations=args.iterations, payload_bytes=args.payload_bytes, rounds=args.rounds)
    breakdown = (
        _benchmark_breakdown(iterations=args.iterations, payload_bytes=args.payload_bytes, rounds=args.rounds)
        if args.breakdown
        else []
    )
    check = {
        "enabled": args.check,
        "target_speedup": 1.5,
        "eligible": args.payload_bytes in (64 * 1024, 256 * 1024),
        "workload": "four-operation constructor mix with a 64 KiB release or 256 KiB full payload",
    }
    failures = []
    if args.check and not check["eligible"]:
        failures.append(
            {
                "type": "BenchmarkConfigurationError",
                "message": "the TL speed target requires a 64 KiB or 256 KiB payload",
            }
        )
    elif args.check and result.speedup < 1.5:
        failures.append(
            {
                "type": "PerformanceThresholdError",
                "message": f"generated TL hot mix missed the 1.5x target: {result.speedup:.2f}x",
            }
        )
    report = build_benchmark_report(
        benchmark="generated_tl_hot_mix",
        mode=args.mode,
        warmup=3,
        samples=result.native_ms,
        unit="ms",
        configuration={
            "iterations": args.iterations,
            "payload_bytes": args.payload_bytes,
            "rounds": args.rounds,
            "check": check,
            "breakdown": args.breakdown,
        },
        environment=collect_environment(),
        throughput={
            "native_mix_iterations_per_second": args.iterations / max(result.native_median_ms / 1000, 1e-9),
            "fallback_mix_iterations_per_second": args.iterations / max(result.fallback_median_ms / 1000, 1e-9),
        },
        failures=failures,
        results=[
            {
                "name": "representative_generated_constructor_mix",
                "native_ms": list(result.native_ms),
                "native_statistics_ms": sample_statistics(result.native_ms),
                "fallback_ms": list(result.fallback_ms),
                "fallback_statistics_ms": sample_statistics(result.fallback_ms),
                "speedup": result.speedup,
            },
            *breakdown,
        ],
    )
    print(json.dumps(report, indent=2, sort_keys=True))
    if args.json is not None:
        write_benchmark_report(args.json, report)
    if failures:
        raise RuntimeError(failures[0]["message"])
    return 0


def _benchmark(*, iterations: int, payload_bytes: int, rounds: int) -> Result:
    """Build fixtures, prove parity, warm, then alternate timed implementation batches.

    Args:
        iterations: Positive complete constructor-mix executions per timed batch.
        payload_bytes: Positive fixed payload size used by generated raw objects.
        rounds: Positive number of retained native and fallback batch samples.
    """
    payload = bytes(index & 0xFF for index in range(payload_bytes))
    location = types.InputDocumentFileLocation(
        id=123, access_hash=-456, file_reference=b"file-reference", thumb_size=""
    )
    upload_part = functions.UploadSaveBigFilePart(file_id=123456789, file_part=7, file_total_parts=4096, bytes=payload)
    get_file = functions.UploadGetFile(
        precise=True, cdn_supported=True, location=location, offset=1 << 40, limit=512 * 1024
    )
    file_hash = types.FileHash(offset=1 << 40, limit=512 * 1024, hash=b"h" * 32)
    cdn_file = types.UploadCdnFile(bytes=payload)
    native_encode = fast._native_encode
    native_decode = fast._native_decode

    def run_batch(*, native: bool) -> int:
        """Run the fixed constructor mix with native fast paths enabled or disabled.

        Args:
            native: Whether to restore captured native encoders/decoders for this batch.
        """
        fast._native_encode = native_encode if native else None
        fast._native_decode = native_decode if native else None
        checksum = 0
        for _ in range(iterations):
            checksum += len(upload_part.serialize())
            checksum += len(get_file.serialize())
            checksum += types.FileHash.deserialize(encoded_hash).limit
            checksum += len(types.UploadCdnFile.deserialize(encoded_cdn).bytes)
        return checksum

    try:
        fast._native_encode = None
        fast._native_decode = None
        encoded_upload = upload_part.serialize()
        encoded_get_file = get_file.serialize()
        encoded_hash = file_hash.serialize()
        encoded_cdn = cdn_file.serialize()
        expected_hash = (file_hash, len(encoded_hash))
        expected_cdn = (cdn_file, len(encoded_cdn))
        if decode_object(encoded_hash) != expected_hash or decode_object(encoded_cdn) != expected_cdn:
            raise AssertionError("fallback TL decoded-field parity failed")
        fast._native_encode = native_encode
        fast._native_decode = native_decode
        if upload_part.serialize() != encoded_upload or get_file.serialize() != encoded_get_file:
            raise AssertionError("native and fallback TL encoding parity failed")
        if decode_object(encoded_hash) != expected_hash or decode_object(encoded_cdn) != expected_cdn:
            raise AssertionError("native and fallback TL decoded-field parity failed")
        expected = run_batch(native=False)
        if run_batch(native=True) != expected:
            raise AssertionError("native and fallback TL benchmark mixes produced different output")
        for _ in range(3):
            run_batch(native=True)
            run_batch(native=False)
        native_durations: list[float] = []
        fallback_durations: list[float] = []
        for index in range(rounds):
            order = (True, False) if index % 2 == 0 else (False, True)
            for use_native in order:
                started = time.perf_counter()
                if run_batch(native=use_native) != expected:
                    raise AssertionError("TL benchmark checksum changed")
                duration = (time.perf_counter() - started) * 1000
                (native_durations if use_native else fallback_durations).append(duration)
    finally:
        fast._native_encode = native_encode
        fast._native_decode = native_decode
    return Result(native_ms=tuple(native_durations), fallback_ms=tuple(fallback_durations))


type _Operation = Callable[[], object]


def _breakdown_cases(payload_bytes: int, extension: Any) -> list[tuple[str, _Operation, object, _Operation | None]]:
    """Prepare immutable fixtures and reference outputs outside timed batches.

    Args:
        payload_bytes: Byte length of the upload and unrelated vector suffix.
        extension: Compiled backend supplying direct vector bindings.
    """
    payload = (bytes(range(256)) * ((payload_bytes + 255) // 256))[:payload_bytes]
    part = memoryview(b"pre" + payload + b"tail")[3:-4]
    requests = (
        ("help.getConfig", functions.HelpGetConfig()),
        (
            "users.getUsers_32",
            functions.UsersGetUsers(id=tuple(types.InputUser(user_id=i + 1, access_hash=-i) for i in range(32))),
        ),
        (
            "messages.sendMessage",
            functions.MessagesSendMessage(
                peer=types.InputPeerUser(user_id=42, access_hash=-7),
                message="Hello, world!",
                random_id=1234,
                entities=(types.MessageEntityBold(offset=0, length=5), types.MessageEntityItalic(offset=7, length=5)),
            ),
        ),
        (
            "upload.saveBigFilePart",
            functions.UploadSaveBigFilePart(file_id=1234, file_part=7, file_total_parts=32, bytes=cast(Any, part)),
        ),
    )
    cases: list[tuple[str, _Operation, object, _Operation | None]] = []
    for label, request in requests:
        encoded = request.serialize()
        encode_label = "encode_view" if isinstance(request, functions.UploadSaveBigFilePart) else "encode"
        cases.append((f"{label}.{encode_label}", request.serialize, encoded, None))
        cases.append((f"{label}.decode_bytes", partial(type(request).deserialize, encoded), request, None))
        if isinstance(request, functions.UploadSaveBigFilePart):
            cases.append(
                (f"{label}.decode_view", partial(type(request).deserialize, memoryview(encoded)), request, None)
            )
    for kind, code, base in (("int", "i", -2048), ("long", "q", 1 << 40)):
        direct_encode = getattr(extension, f"tl_encode_{kind}_vector")
        direct_decode = getattr(extension, f"tl_decode_{kind}_vector")
        for count in (2, 4096):
            values = tuple(range(base, base + count))
            wire = struct.pack(f"<Ii{count}{code}", VECTOR_CONSTRUCTOR_ID, count, *values)
            label = f"vector_{kind}_{count}"
            cases.append(
                (f"{label}.encode", partial(encode_vector, values, kind), wire, partial(direct_encode, values))
            )
            for suffix, data in (("bytes", wire), ("view_with_suffix", memoryview(wire + payload))):
                cases.append(
                    (
                        f"{label}.decode_{suffix}",
                        partial(decode_vector, data, 0, kind),
                        (values, len(wire)),
                        partial(direct_decode, data, 0),
                    )
                )
    return cases


def _python_peak(operation: _Operation) -> int | None:
    """Measure one call's Python-visible peak without disturbing an existing tracer.

    Args:
        operation: A warmed encode or decode operation.
    """
    if tracemalloc.is_tracing():
        return None
    tracemalloc.start()
    try:
        operation()
        return tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()


def _benchmark_breakdown(*, iterations: int, payload_bytes: int, rounds: int) -> list[dict[str, Any]]:
    """Rotate implementations for each operation and verify exact parity before timing.

    Args:
        iterations: Calls to each operation per timed batch.
        payload_bytes: Raw upload size and unrelated trailing bytes for vector views.
        rounds: Retained samples per operation and implementation.
    """
    selected = native._native_impl
    if not selected.native_available():
        raise RuntimeError("the TL breakdown requires the compiled primitive bindings")
    encode, decode = fast._native_encode, fast._native_decode

    def select(implementation: str) -> None:
        """Switch both primitive and generated dispatch outside the timed interval.

        Args:
            implementation: Selected public, Python or direct extension route.
        """
        python = implementation == "python"
        native._native_impl = native._fallback_impl if python else selected
        fast._native_encode = None if python else encode
        fast._native_decode = None if python else decode

    results: list[dict[str, Any]] = []
    try:
        select("python")
        for name, operation, expected, direct in _breakdown_cases(payload_bytes, selected):
            operations = {"dispatch": operation, "python": operation}
            if direct is not None:
                operations["native_direct"] = direct
            labels = tuple(operations)
            samples: dict[str, list[float]] = {label: [] for label in labels}
            for index in range(-3, rounds):
                pivot = index % len(labels)
                for label in labels[pivot:] + labels[:pivot]:
                    select(label)
                    run = operations[label]
                    if index == -3 and run() != expected:
                        raise AssertionError(f"TL parity failed for {name} via {label}")
                    started = time.perf_counter_ns()
                    for _ in range(iterations):
                        run()
                    elapsed = time.perf_counter_ns() - started
                    if index >= 0:
                        samples[label].append(elapsed / 1e6)
            implementations = {}
            for label, durations in samples.items():
                select(label)
                implementations[label] = {
                    "batch_ms": durations,
                    "statistics_ms": sample_statistics(durations),
                    "median_ns_per_call": statistics.median(durations) * 1e6 / iterations,
                    "python_peak_bytes_per_call": _python_peak(operations[label]),
                }
            results.append({"name": name, "implementations": implementations})
    finally:
        select("dispatch")
    return results


if __name__ == "__main__":
    raise SystemExit(main())
