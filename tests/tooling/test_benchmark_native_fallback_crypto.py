from __future__ import annotations

from types import SimpleNamespace

import pytest
import tools.bench.benchmark_native_fallback_crypto as benchmark


def test_paired_samples_alternate_first_implementation_and_check_warmup_parity() -> None:
    calls = []
    case = benchmark.BenchmarkCase("paired", lambda: calls.append("native"), lambda: calls.append("fallback"))
    record = benchmark._measure_case(case, runs=2)
    assert calls == ["fallback", "native", "fallback", "native", "native", "fallback"]
    assert record["fallback"]["runs"] == record["native"]["runs"] == 2
    with pytest.raises(AssertionError, match="different"):
        benchmark._measure_case(benchmark.BenchmarkCase("mismatch", lambda: b"a", lambda: b"b"), runs=1)


def test_native_fallback_case_reports_an_unavailable_cryptography_fallback_without_hiding_native_results() -> None:
    case = benchmark.BenchmarkCase(name="native_only", native=lambda: b"result", python=None)

    record = benchmark._measure_case(case, runs=1)

    assert record["name"] == "native_only"
    assert record["fallback"] is None
    assert record["fallback_unavailable_reason"] == "cryptography is not installed on this platform"
    assert record["native"]["runs"] == 1
    assert record["fallback_over_native_median"] is None


def test_public_envelope_benchmark_reports_only_available_backends_and_checks_payloads(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(benchmark, "native_available", lambda: False)
    monkeypatch.setattr(benchmark, "_CRYPTOGRAPHY_AVAILABLE", False)
    key, payload = bytes(range(256)), bytes(range(256))
    assert benchmark._measure_public_envelopes(key, payload, runs=1) == []
    monkeypatch.setattr(benchmark, "_CRYPTOGRAPHY_AVAILABLE", True)
    monkeypatch.setattr(benchmark, "encode_encrypted_message", lambda *_args, **_kwargs: b"wire")
    monkeypatch.setattr(benchmark, "decode_encrypted_message", lambda *_args, **_kwargs: SimpleNamespace(body=b"wrong"))
    with pytest.raises(AssertionError, match="payload mismatch"):
        benchmark._measure_public_envelopes(key, payload, runs=1)
