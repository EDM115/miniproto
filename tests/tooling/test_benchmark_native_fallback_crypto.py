from __future__ import annotations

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
