from __future__ import annotations

import asyncio
import json
from collections import Counter
from typing import Any

import pytest
import tools.bench.benchmark_media_scheduler as benchmark
from tools.bench.benchmark_media_scheduler import run_scheduler_benchmark


def test_scheduler_benchmark_json_proves_cap_fairness_cancellation_and_isolation() -> None:
    async def scenario() -> tuple[dict[str, Any], str]:
        loop = asyncio.get_running_loop()
        actual_backend = f"{type(loop).__module__}.{type(loop).__name__}"
        report = await run_scheduler_benchmark(
            transfers=4, parts_per_transfer=8, part_size=128 * 1024, max_bytes=256 * 1024
        )
        return report, actual_backend

    measured, actual_backend = asyncio.run(scenario())
    report = json.loads(json.dumps(measured, sort_keys=True))

    assert report["workload"]["transfers"] == 4
    assert report["accounting"]["peak_active_bytes"] <= 256 * 1024
    assert report["accounting"]["active_bytes_after"] == 0
    assert report["accounting"]["queued_bytes_after"] == 0
    assert report["accounting"]["minimum_grants"] == 8
    assert report["accounting"]["maximum_grants"] == 8
    assert report["accounting"]["grant_ratio"] == 1.0
    assert (
        report["fairness"]["max_competing_grant_imbalance"] <= report["fairness"]["allowed_competing_grant_imbalance"]
    )
    assert report["fairness"]["completed_transfers_excluded"] is True
    assert len(report["fairness"]["grant_order"]) == 32
    assert report["failures"] == []
    assert report["event_loop"]["running_backend"] == actual_backend
    assert report["isolation"]["different_dc_progressed_while_primary_full"] is True
    assert report["isolation"]["upload_progressed_while_download_full"] is True
    assert report["cancellation"]["queued_waiter_cancelled"] is True
    assert report["cancellation"]["leaked_bytes"] == 0
    aggregate = report["aggregate"]
    assert aggregate["requested_bytes"] == 4 * 8 * 128 * 1024
    assert aggregate["permits"] == 4 * 8
    assert aggregate["permits_per_second"] == pytest.approx(32 / aggregate["duration_seconds"])
    assert len(report["transfers"]) == 4

    transfer_ids = {transfer["transfer_id"] for transfer in report["transfers"]}
    assert len(transfer_ids) == 4
    assert all(isinstance(transfer_id, str) and transfer_id for transfer_id in transfer_ids)
    assert Counter(report["fairness"]["grant_order"]) == dict.fromkeys(transfer_ids, 8)
    for transfer in report["transfers"]:
        assert transfer["permits"] == 8
        assert transfer["requested_bytes"] == 8 * 128 * 1024
        assert transfer["permits_per_second"] == pytest.approx(8 / transfer["duration_seconds"])


def test_scheduler_fairness_rejects_monopolization_despite_equal_completed_counts(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    gather = asyncio.gather
    primary = True

    async def serialize_primary(*coroutines, **kwargs):
        nonlocal primary
        if primary:
            primary = False
            return [await coroutine for coroutine in coroutines]
        return await gather(*coroutines, **kwargs)

    monkeypatch.setattr(benchmark.asyncio, "gather", serialize_primary)
    report = asyncio.run(
        run_scheduler_benchmark(transfers=4, parts_per_transfer=8, part_size=128 * 1024, max_bytes=256 * 1024)
    )

    assert report["fairness"]["max_competing_grant_imbalance"] == 7
    assert report["fairness"]["allowed_competing_grant_imbalance"] == 2
    assert report["accounting"]["minimum_grants"] == report["accounting"]["maximum_grants"] == 8
    assert report["failures"][0]["type"] == "SchedulerFairnessError"
    primary = True
    assert (
        benchmark.main(
            ["--transfers", "4", "--parts-per-transfer", "8", "--part-size", "131072", "--max-bytes", "262144"]
        )
        == 1
    )
    assert json.loads(capsys.readouterr().out)["failures"][0]["type"] == "SchedulerFairnessError"


@pytest.mark.parametrize(("lanes", "setups"), [(1, 0), (2, 1)])
def test_mixed_lane_benchmark_counts_actual_requests_and_respects_both_budgets(
    capsys: pytest.CaptureFixture[str], lanes: int, setups: int
) -> None:
    unit = 64 * 1024
    args = [
        "--lanes", str(lanes), "--transfers", "2", "--parts-per-transfer", "3", "--part-size", str(2 * unit),
        "--max-bytes", str(4 * unit), "--shared-max-bytes", str(2 * unit), "--setup-ms", "0", "--hold-ms", "0",
    ]  # fmt: skip
    assert benchmark.main(args) == 0
    report = json.loads(capsys.readouterr().out)
    assert not report["failures"]
    assert report["workload"]["initial_warm_lanes"] == 1
    assert report["lanes"]["new_senders"] == setups
    assert len(report["lanes"]["background_requests"]) == setups + 1
    assert sum(report["lanes"]["background_requests"]) == 6
    assert sum(report["lanes"]["probe_requests"]) == 8
    assert report["accounting"] == {"peak_active_bytes": 2 * unit, "active_bytes_after": 0, "queued_bytes_after": 0}
    aggregate = report["aggregate"]
    assert aggregate["permits"] == 14
    assert aggregate["requested_bytes"] == 6 * 2 * unit + 8 * 4096
    assert aggregate["mib_per_second"] == pytest.approx(aggregate["requested_bytes"] / aggregate["duration_seconds"] / 2**20)  # fmt: skip
    latency = report["probe_latency_seconds"]
    assert 0 <= latency["p50"] <= latency["p95"] <= latency["max"] <= aggregate["duration_seconds"]


@pytest.mark.parametrize(
    "options",
    [
        {"lanes": 0},
        {"part_size": 12288},
        {"setup_ms": float("inf")},
        {"hold_ms": -1},
        {"max_bytes": 4096},
        {"shared_max_bytes": 4096},
    ],
)
def test_mixed_lane_benchmark_rejects_an_invalid_workload(options: dict[str, Any]) -> None:
    workload: dict[str, Any] = {"lanes": 2, "transfers": 2, "parts_per_transfer": 1, "part_size": 4096, "max_bytes": 65536}  # fmt: skip
    with pytest.raises(ValueError):
        asyncio.run(benchmark.run_lane_benchmark(**(workload | options)))


@pytest.mark.parametrize(
    "args",
    [
        ["--lanes", "2", "--clients", "2"],
        ["--lanes", "2", "--wire-slots", "1"],
        ["--lanes", "2", "--trace-allocations"],
        ["--setup-ms", "0"],
    ],
)
def test_lane_benchmark_options_do_not_change_other_workloads(args: list[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        benchmark.parse_args(args)
    assert exc.value.code == 2
