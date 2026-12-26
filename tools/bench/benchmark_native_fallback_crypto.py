"""Measure parity-checked native and fallback crypto, envelope and TL workloads.

Durations are wall-clock milliseconds per call after one warmup call, except for the first-run DH fixtures. Reports retain all samples and their median, and include a native/fallback ratio only after normalized output parity passes. Public envelope cases separately measure the selected backend, including dispatch and random padding on encode. Unavailable implementations appear as null results. Ratios describe this host and workload. CPU governor, interpreter and extension builds, crypto provider and system load can change them.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import os
import statistics
import time
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from importlib.util import find_spec
from pathlib import Path
from types import ModuleType
from typing import Any

import miniproto._native_fallback as python_impl
from miniproto.auth.dh_validation import _validate_safe_prime_and_generator_cached, validate_safe_prime_and_generator
from miniproto.crypto.native import native_available
from miniproto.mtproto.codec import decode_encrypted_message, encode_encrypted_message, encode_ping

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

_TELEGRAM_DH_PRIME = int(
    "C71CAEB9C6B1C9048E6C522F70F13F73980D40238E3E21C14934D037563D930F48198A0AA7C14058229493D22530F4DBFA336F6E0AC925139543AED44CCE7C3720FD51F69458705AC68CD4FE6B6B13ABDC9746512969328454F18FAF8C595F642477FE96BB2A941D5BCD1D4AC8CC49880708FA9B378E3C4F3A9060BEE67CF9A4A4A695811051907E162753B56B0F6B410DBA74D8A84B2A14B3144E0EF1284754FD17ED950D5965B4B9DD46582DB1178D169C6BC465B0D6FF9CA3928FEF5B9AE4E418FC15E83EBEA0F87FA9FF5EED70050DED2849F47BF959D956850CE929851F0D8115F635B105EE2E4E15D04B2454BF6F4FADF034B10403119CD8E3B92FCC5B",
    16,
)
# RFC 3526, section 3, 2048-bit MODP group (group 14):
# https://www.rfc-editor.org/rfc/rfc3526#section-3
_RFC3526_GROUP14_SOURCE = "https://www.rfc-editor.org/rfc/rfc3526#section-3"
_RFC3526_GROUP14_PRIME_BYTES = bytes.fromhex(
    "FFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80DC1CD129024E088A67CC74020BBEA63B139B22514A08798E3404DDEF9519B3CD3A431B302B0A6DF25F14374FE1356D6D51C245E485B576625E7EC6F44C42E9A637ED6B0BFF5CB6F406B7EDEE386BFB5A899FA5AE9F24117C4B1FE649286651ECE45B3DC2007CB8A163BF0598DA48361C55D39A69163FA8FD24CF5F83655D23DCA3AD961C62F356208552BB9ED529077096966D670C354E4ABC9804F1746C08CA18217C32905E462E36CE3BE39E772C180E86039B2783A2EC07A28FB5C55DF06F4C52C9DE2BCBF6955817183995497CEA956AE515D2261898FA051015728E5A8AACAA68FFFFFFFFFFFFFFFF"
)
_RFC3526_GROUP14_PRIME = int.from_bytes(_RFC3526_GROUP14_PRIME_BYTES, "big")
_RFC3526_GROUP14_SHA256 = "d66436f79bbd6b2e38c0ffbd079be904d2641415e2e67140e09448be9a60890e"
try:
    _CRYPTOGRAPHY_AVAILABLE = find_spec("cryptography") is not None
except ModuleNotFoundError:
    _CRYPTOGRAPHY_AVAILABLE = False


@dataclass(frozen=True, slots=True)
class BenchmarkResult:
    """One implementation's wall-clock samples, expressed in milliseconds.

    Attributes:
        name: Stable workload-and-implementation label for the sample series.
        samples_ms: Retained single-call wall-clock durations in milliseconds.
    """

    name: str
    samples_ms: tuple[float, ...]

    @property
    def runs(self) -> int:
        """Return the number of measured samples, excluding warmups."""
        return len(self.samples_ms)

    @property
    def median_ms(self) -> float:
        """Return the median observed duration in milliseconds."""
        return statistics.median(self.samples_ms)


@dataclass(frozen=True, slots=True)
class BenchmarkCase:
    """One parity-checked native-versus-fallback workload, with optional sides.

    Attributes:
        name: Stable workload name written to the report.
        native: Bound extension callable or ``None`` when native is unavailable.
        python: Bound fallback callable or ``None`` when its dependency is unavailable.
    """

    name: str
    native: Callable[[], object] | None
    python: Callable[[], object] | None


def parse_args(argv: Sequence[str] | None = None, env: Mapping[str, str] | None = None) -> argparse.Namespace:
    """Parse the benchmark CLI, with explicit arguments taking precedence over environment defaults.

    Args:
        argv: Optional argument tokens; ``None`` reads the process command line.
        env: Optional environment mapping; ``None`` reads ``os.environ``.

    Raises:
        ValueError: ``MINIPROTO_BENCH_RUNS`` is configured but is not an integer.
        SystemExit: CLI parsing fails or the resolved run count is not positive.
    """
    values = os.environ if env is None else env
    parser = argparse.ArgumentParser(description="Benchmark native crypto/envelope/TL primitives against fallbacks")
    parser.add_argument(
        "--mode",
        choices=("smoke", "full"),
        default=values.get("MINIPROTO_BENCH_MODE", "smoke"),
        help="workload size; defaults to MINIPROTO_BENCH_MODE or smoke",
    )
    parser.add_argument(
        "--runs",
        type=int,
        default=int(values["MINIPROTO_BENCH_RUNS"]) if values.get("MINIPROTO_BENCH_RUNS") else None,
        help="samples per primitive; defaults to MINIPROTO_BENCH_RUNS or the selected mode's built-in count",
    )
    parser.add_argument(
        "--json",
        type=Path,
        default=Path(values["MINIPROTO_BENCH_JSON"]) if values.get("MINIPROTO_BENCH_JSON") else None,
        help="optional JSON report path to create or replace; defaults to MINIPROTO_BENCH_JSON",
    )
    args = parser.parse_args(argv)
    if args.runs is None:
        args.runs = 3 if args.mode == "smoke" else 10
    if args.runs < 1:
        parser.error("--runs must be positive")
    return args


def benchmark_result_record(result: BenchmarkResult) -> dict[str, Any]:
    """Serialize one measured implementation with its full distribution.

    Args:
        result: Sample series to expose with reporting statistics.
    """
    return {
        "runs": result.runs,
        "samples_ms": list(result.samples_ms),
        "statistics_ms": sample_statistics(result.samples_ms),
    }


def main(argv: Sequence[str] | None = None) -> int:
    """Run configured crypto/TL workloads and emit a normalized JSON report.

    The report uses milliseconds per complete callable invocation.  It records
    unavailable sides rather than substituting a different workload and raises
    when the fixed RFC fixture or a native/fallback output comparison fails.
    Command-line ``--runs`` changes only the number of retained samples.

    Args:
        argv: Optional CLI tokens; ``None`` reads the process command line.
    """
    args = parse_args(argv)
    native_impl = _load_native_module()
    key = bytes(range(32))
    iv_ige = bytes(range(32, 64))
    iv_ctr = bytes(range(16))
    auth_key = bytes(range(256))
    payload = bytes((index * 17) % 256 for index in range(16 * 1024))
    payload_1m = bytes((index * 31) % 256 for index in range(1024 * 1024))
    padded_payload = payload + (b"p" * 16)
    msg_key = python_impl.mtproto_message_key(auth_key, padded_payload, True)
    padded_payload_1m = payload_1m + (b"p" * 16)
    envelope_padding = b"p" * 16
    envelope_packet: bytes | None
    if _CRYPTOGRAPHY_AVAILABLE:
        envelope_packet = python_impl.mtproto_encode_message(
            auth_key, 0x0102030405060708, 0x1112131415161718, 0x2122232425262728, 3, payload, True, envelope_padding
        )
    elif native_impl is not None:
        envelope_packet = bytes(
            native_impl.mtproto_encode_message(
                auth_key, 0x0102030405060708, 0x1112131415161718, 0x2122232425262728, 3, payload, True, envelope_padding
            )
        )
    else:
        envelope_packet = None
    int_values = tuple(range(10_000))
    long_values = tuple(index * 10_000_000_000 for index in range(2_000))

    benchmarks = (
        BenchmarkCase(
            "sha256_1m", _call(native_impl, "sha256_digest", payload_1m), lambda: python_impl.sha256_digest(payload_1m)
        ),
        BenchmarkCase(
            "xor_bytes_16k",
            _call(native_impl, "xor_bytes", payload, payload),
            lambda: python_impl.xor_bytes(payload, payload),
        ),
        BenchmarkCase(
            "aes_ige_roundtrip_16k",
            _call_aes_ige_roundtrip(native_impl, payload, key, iv_ige),
            _cryptography_fallback(
                lambda: python_impl.aes_256_ige_decrypt(
                    python_impl.aes_256_ige_encrypt(payload, key, iv_ige), key, iv_ige
                )
            ),
        ),
        BenchmarkCase(
            "aes_ctr_16k",
            _call(native_impl, "aes_256_ctr_crypt", payload, key, iv_ctr),
            _cryptography_fallback(lambda: python_impl.aes_256_ctr_crypt(payload, key, iv_ctr)),
        ),
        BenchmarkCase(
            "aes_ctr_1m",
            _call(native_impl, "aes_256_ctr_crypt", payload_1m, key, iv_ctr),
            _cryptography_fallback(lambda: python_impl.aes_256_ctr_crypt(payload_1m, key, iv_ctr)),
        ),
        *_media_cases(native_impl, key, iv_ctr, payload, payload_1m),
        BenchmarkCase(
            "mtproto_message_key_16k",
            _call(native_impl, "mtproto_message_key", auth_key, padded_payload, True),
            lambda: python_impl.mtproto_message_key(auth_key, padded_payload, True),
        ),
        BenchmarkCase(
            "mtproto_derive_aes_key_iv",
            _call(native_impl, "mtproto_derive_aes_key_iv", auth_key, msg_key, True),
            lambda: python_impl.mtproto_derive_aes_key_iv(auth_key, msg_key, True),
        ),
        BenchmarkCase(
            "mtproto_encrypt_payload_16k",
            _call(native_impl, "mtproto_encrypt_payload", auth_key, padded_payload, True),
            _cryptography_fallback(lambda: python_impl.mtproto_encrypt_payload(auth_key, padded_payload, True)),
        ),
        BenchmarkCase(
            "mtproto_encode_message_16k",
            _call(
                native_impl,
                "mtproto_encode_message",
                auth_key,
                0x0102030405060708,
                0x1112131415161718,
                0x2122232425262728,
                3,
                payload,
                True,
                envelope_padding,
            ),
            _cryptography_fallback(
                lambda: python_impl.mtproto_encode_message(
                    auth_key,
                    0x0102030405060708,
                    0x1112131415161718,
                    0x2122232425262728,
                    3,
                    payload,
                    True,
                    envelope_padding,
                )
            ),
        ),
        BenchmarkCase(
            "mtproto_decode_message_16k",
            _call(native_impl, "mtproto_decode_message", auth_key, envelope_packet, True)
            if envelope_packet is not None
            else None,
            _cryptography_fallback(lambda: python_impl.mtproto_decode_message(auth_key, envelope_packet, True))
            if envelope_packet is not None
            else None,
        ),
        BenchmarkCase(
            "mtproto_encrypt_payload_1m",
            _call(native_impl, "mtproto_encrypt_payload", auth_key, padded_payload_1m, True),
            _cryptography_fallback(lambda: python_impl.mtproto_encrypt_payload(auth_key, padded_payload_1m, True)),
        ),
        BenchmarkCase(
            "tl_encode_decode_int_10k",
            _call_tl_int_loop(native_impl, int_values),
            lambda: _tl_int_loop(python_impl, int_values),
        ),
        BenchmarkCase(
            "tl_encode_decode_int_vector_10k",
            _call_tl_int_vector_loop(native_impl, int_values),
            lambda: _tl_int_vector_loop(python_impl, int_values),
        ),
        BenchmarkCase(
            "tl_encode_decode_long_vector_2k",
            _call_tl_long_vector_loop(native_impl, long_values),
            lambda: _tl_long_vector_loop(python_impl, long_values),
        ),
    )

    results: list[dict[str, Any]] = []
    _validate_safe_prime_and_generator_cached.cache_clear()
    dh_first = _run(
        "telegram_dh_group_validation:first",
        lambda: validate_safe_prime_and_generator(_TELEGRAM_DH_PRIME, 3),
        runs=1,
        warmup=0,
    )
    dh_cached = _run(
        "telegram_dh_group_validation:cached",
        lambda: validate_safe_prime_and_generator(_TELEGRAM_DH_PRIME, 3),
        runs=1_000,
    )
    actual_group14_digest = hashlib.sha256(_RFC3526_GROUP14_PRIME_BYTES).hexdigest()
    if actual_group14_digest != _RFC3526_GROUP14_SHA256:
        raise AssertionError("RFC 3526 group 14 fixture digest does not match")
    _validate_safe_prime_and_generator_cached.cache_clear()
    dh_fallback = _run(
        "telegram_dh_group_validation:rfc3526_group14_fallback_sync",
        lambda: validate_safe_prime_and_generator(_RFC3526_GROUP14_PRIME, 2),
        runs=1,
        warmup=0,
    )
    dh_fallback_cached = _run(
        "telegram_dh_group_validation:rfc3526_group14_cached",
        lambda: validate_safe_prime_and_generator(_RFC3526_GROUP14_PRIME, 2),
        runs=1_000,
    )
    results.append(
        {
            "name": "telegram_dh_group_validation",
            "embedded_first": benchmark_result_record(dh_first),
            "embedded_cached": benchmark_result_record(dh_cached),
            "fallback_sync": benchmark_result_record(dh_fallback),
            "fallback_cached": benchmark_result_record(dh_fallback_cached),
            "fallback_generator": 2,
            "fallback_sha256": actual_group14_digest,
            "fallback_source": _RFC3526_GROUP14_SOURCE,
        }
    )
    for case in benchmarks:
        results.append(_measure_case(case, runs=args.runs))
    results.extend(_measure_public_envelopes(auth_key, payload_1m[: 512 * 1024], runs=args.runs))
    report = build_benchmark_report(
        benchmark="native_fallback_crypto_envelope_tl",
        mode=args.mode,
        warmup=1,
        samples=(),
        unit="ms",
        configuration={
            "runs": args.runs,
            "payload_bytes": len(payload),
            "large_payload_bytes": len(payload_1m),
            "cryptography_available": _CRYPTOGRAPHY_AVAILABLE,
        },
        environment=collect_environment(),
        results=results,
    )
    if args.json is not None:
        write_benchmark_report(args.json, report)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


def _media_cases(
    native_impl: ModuleType | None, key: bytes, iv: bytes, payload: bytes, payload_1m: bytes
) -> list[BenchmarkCase]:
    """Compare media primitives on small chunks and both sides of the dispatch threshold.

    Args:
        native_impl: Optional Rust extension.
        key: Fixed synthetic 32-byte key.
        iv: Fixed synthetic 16-byte IV.
        payload: Block-aligned 16 KiB fixture.
        payload_1m: Block-aligned 1 MiB fixture.
    """
    cases = []
    for mode in ("ctr_crypt", "cbc_encrypt", "cbc_decrypt"):
        operation = f"aes_256_{mode}"
        for size, data in (("256b", payload[:256]), ("16k", payload), ("1m", payload_1m)):
            if mode == "ctr_crypt" and size != "256b":
                continue
            cases.append(
                BenchmarkCase(
                    f"aes_{mode}_{size}",
                    _call(native_impl, operation, data, key, iv),
                    _call(python_impl, operation, data, key, iv) if _CRYPTOGRAPHY_AVAILABLE else None,
                )
            )
    return cases


def _measure_public_envelopes(auth_key: bytes, file_body: bytes, *, runs: int) -> list[dict[str, Any]]:
    """Measure the selected sender-facing envelope API with pre-serialized bodies and no transport.

    Args:
        auth_key: Synthetic 256-byte authorization key for both directions of the local round trip.
        file_body: Four-byte-aligned file payload, normally 512 KiB.
        runs: Number of retained wall-clock samples per workload.
    """
    compiled = native_available()
    if not compiled and not _CRYPTOGRAPHY_AVAILABLE:
        return []
    msg_id = 0x2122232425262728
    ping = encode_ping(1)

    def small_roundtrips() -> None:
        """Include random padding, encryption, verified decryption and body comparison for 256 small RPCs."""
        for _ in range(256):
            packet = encode_encrypted_message(auth_key, 1, 2, msg_id, 3, ping)
            if decode_encrypted_message(auth_key, packet, client_to_server=True).body != ping:
                raise AssertionError("small MTProto envelope payload mismatch")

    def encode_file() -> bytes:
        """Encrypt one pre-serialized payload with fresh random padding."""
        return encode_encrypted_message(auth_key, 1, 2, msg_id, 3, file_body)

    packet = encode_file()
    view = memoryview(packet)
    for source in (packet, view):
        if decode_encrypted_message(auth_key, source, client_to_server=True).body != file_body:
            raise AssertionError("file envelope payload mismatch")
    cases = (
        ("public_mtproto_ping_roundtrip_256", small_roundtrips, len(ping), 256),
        ("public_mtproto_file_encode", encode_file, len(file_body), 1),
        (
            "public_mtproto_file_decode_bytes",
            lambda: decode_encrypted_message(auth_key, packet, client_to_server=True),
            len(file_body),
            1,
        ),
        (
            "public_mtproto_file_decode_memoryview",
            lambda: decode_encrypted_message(auth_key, view, client_to_server=True),
            len(file_body),
            1,
        ),
    )
    return [
        {
            "name": name,
            "backend": "rust" if compiled else "python",
            "body_bytes": body_size,
            "messages_per_sample": count,
            "selected": benchmark_result_record(_run(name, operation, runs=runs)),
        }
        for name, operation, body_size, count in cases
    ]


def _load_native_module() -> ModuleType | None:
    """Import the optional extension, returning ``None`` only on import failure."""
    try:
        return importlib.import_module("miniproto._native")
    except ImportError:
        return None


def _call(module: ModuleType | None, name: str, *args: object) -> Callable[[], object] | None:
    """Bind an extension callable and fixed arguments when that module exists.

    Args:
        module: Imported native extension or ``None`` when it is unavailable.
        name: Native attribute name to bind.
        *args: Positional workload arguments captured by the returned callable.
    """
    if module is None:
        return None
    func = getattr(module, name)
    return lambda: func(*args)


def _cryptography_fallback(function: Callable[[], object]) -> Callable[[], object] | None:
    """Keep a fallback case only when its ``cryptography`` dependency is present.

    Args:
        function: Bound fallback workload requiring ``cryptography``.
    """
    return function if _CRYPTOGRAPHY_AVAILABLE else None


def _call_aes_ige_roundtrip(
    module: ModuleType | None, payload: bytes, key: bytes, iv: bytes
) -> Callable[[], object] | None:
    """Build the fixed AES-IGE encrypt/decrypt round-trip workload if native exists.

    Args:
        module: Imported native extension or ``None`` when unavailable.
        payload: Fixed block-aligned plaintext bytes for the workload.
        key: Fixed 32-byte AES-256 key.
        iv: Fixed 32-byte AES-IGE chaining IV.
    """
    if module is None:
        return None
    return lambda: module.aes_256_ige_decrypt(module.aes_256_ige_encrypt(payload, key, iv), key, iv)


def _call_tl_int_loop(module: ModuleType | None, values: tuple[int, ...]) -> Callable[[], object] | None:
    """Bind a repeated scalar TL integer encode/decode workload when available.

    Args:
        module: Native extension to exercise or ``None`` when unavailable.
        values: Fixed signed integers processed by the returned loop.
    """
    if module is None:
        return None
    return lambda: _tl_int_loop(module, values)


def _call_tl_int_vector_loop(module: ModuleType | None, values: tuple[int, ...]) -> Callable[[], object] | None:
    """Bind the integer-vector encode/decode workload when native exists.

    Args:
        module: Native extension to exercise or ``None`` when unavailable.
        values: Fixed signed 32-bit values for the Vector workload.
    """
    if module is None:
        return None
    return lambda: _tl_int_vector_loop(module, values)


def _call_tl_long_vector_loop(module: ModuleType | None, values: tuple[int, ...]) -> Callable[[], object] | None:
    """Bind the long-vector encode/decode workload when native exists.

    Args:
        module: Native extension to exercise or ``None`` when unavailable.
        values: Fixed signed 64-bit values for the Vector workload.
    """
    if module is None:
        return None
    return lambda: _tl_long_vector_loop(module, values)


def _run(name: str, func: Callable[[], object], runs: int = 10, *, warmup: int = 1) -> BenchmarkResult:
    """Warm a callable, then collect ``runs`` single-call wall-clock samples in ms.

    Args:
        name: Stable label retained on the resulting sample series.
        func: Zero-argument workload timed once per retained sample.
        runs: Positive number of retained timed samples, defaulting to ten.
        warmup: Untimed invocations before sampling, defaulting to one.
    """
    for _ in range(warmup):
        func()
    durations: list[float] = []
    for _ in range(runs):
        start = time.perf_counter()
        func()
        durations.append((time.perf_counter() - start) * 1000)
    return BenchmarkResult(name=name, samples_ms=tuple(durations))


def _measure_case(case: BenchmarkCase, *, runs: int) -> dict[str, Any]:
    """Measure available sides and compute a median ratio only after parity passes.

    Args:
        case: Optional native/fallback workload pair to measure.
        runs: Positive number of retained samples per available side.
    """
    sides = [(name, func) for name, func in (("fallback", case.python), ("native", case.native)) if func is not None]
    warmup = {name: _normalize_result(func()) for name, func in sides}
    if len(sides) == 2 and warmup["native"] != warmup["fallback"]:
        raise AssertionError(f"{case.name} produced different native and Python fallback outputs")
    samples: dict[str, list[float]] = {name: [] for name, _ in sides}
    for index in range(runs):
        for name, func in sides if index % 2 == 0 else reversed(sides):
            start = time.perf_counter_ns()
            func()
            samples[name].append((time.perf_counter_ns() - start) / 1_000_000)
    results = {name: BenchmarkResult(f"{case.name}:{name}", tuple(series)) for name, series in samples.items()}
    fallback_result = results.get("fallback")
    native_result = results.get("native")
    record: dict[str, Any] = {
        "name": case.name,
        "fallback": benchmark_result_record(fallback_result) if fallback_result is not None else None,
        "native": benchmark_result_record(native_result) if native_result is not None else None,
        "fallback_over_native_median": None,
    }
    if fallback_result is None:
        record["fallback_unavailable_reason"] = "cryptography is not installed on this platform"
    if fallback_result is not None and native_result is not None:
        record["fallback_over_native_median"] = (
            fallback_result.median_ms / native_result.median_ms if native_result.median_ms else float("inf")
        )
    return record


def _tl_int_loop(module: ModuleType, values: tuple[int, ...]) -> int:
    """Encode and decode every supplied signed TL integer, returning a checksum.

    Args:
        module: Native or fallback implementation supplying TL scalar methods.
        values: Fixed signed integers to round-trip and sum.
    """
    total = 0
    for value in values:
        decoded, _offset = module.tl_decode_int(module.tl_encode_int(value), 0)
        total += decoded
    return total


def _tl_int_vector_loop(module: ModuleType, values: tuple[int, ...]) -> object:
    """Round-trip one integer vector through the selected module.

    Args:
        module: Native or fallback implementation supplying vector methods.
        values: Fixed signed 32-bit vector contents.
    """
    encoded = module.tl_encode_int_vector(values)
    return module.tl_decode_int_vector(encoded, 0)


def _tl_long_vector_loop(module: ModuleType, values: tuple[int, ...]) -> object:
    """Round-trip one long vector through the selected module.

    Args:
        module: Native or fallback implementation supplying vector methods.
        values: Fixed signed 64-bit vector contents.
    """
    encoded = module.tl_encode_long_vector(values)
    return module.tl_decode_long_vector(encoded, 0)


def _normalize_result(value: object) -> object:
    """Normalize list/tuple vector results before exact parity comparison.

    Args:
        value: Result returned by one native or fallback workload.
    """
    if (
        isinstance(value, tuple)
        and len(value) == 2
        and isinstance(value[0], list | tuple)
        and isinstance(value[1], int)
    ):
        return tuple(value[0]), value[1]
    return value


if __name__ == "__main__":
    raise SystemExit(main())
