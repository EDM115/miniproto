from __future__ import annotations

import asyncio
import json
import shutil
import subprocess
from collections.abc import Mapping
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from types import SimpleNamespace
from typing import Any, TextIO

import pytest
import tools.bench.reporting as reporting
from examples.benchmarks import report as client_report
from examples.benchmarks import run as client_run
from tools.bench import benchmark_delivery, benchmark_imports, benchmark_session_storage
from tools.bench import benchmark_live_media_limit as benchmark
from tools.bench import benchmark_matrix as matrix
from tools.bench.reporting import (
    BENCHMARK_SCHEMA,
    LoopLagProbe,
    _advance_probe_target,
    build_benchmark_report,
    sample_statistics,
    write_benchmark_report,
)
from tools.ci_summary import benchmark_smoke_summary

from miniproto.file_id import encode_file_id
from miniproto.media.download import MediaDownloadResult
from miniproto.types import Media


def test_client_versions_follow_adapter_pins_and_require_consistent_releases(tmp_path: Path) -> None:
    source = client_run.SOURCE
    for name in json.loads((source / "files.json").read_text()):
        if name.endswith((".toml", ".csproj", "go.mod", "package.json", "versions.json")):
            target = tmp_path / name
            target.parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(source / name, target)
    (tmp_path / "pyproject.toml").write_text('[project]\nversion = "1.2.3"\n')
    js = tmp_path / "js/package.json"
    package = json.loads(js.read_text())
    package["dependencies"]["@mtkruto/node"] = "0.1.2"
    js.write_text(json.dumps(package))
    pins = client_run.client_versions(tmp_path, tmp_path)
    assert pins["miniproto"] == "1.2.3"
    assert pins["mtkruto"] == "0.1.2"
    (tmp_path / "loop/Cargo.toml").write_text('[dependencies]\nauragram = "=99.99.99"\n')
    with pytest.raises(ValueError, match="auragram"):
        client_run.client_versions(tmp_path, tmp_path)


def test_report_rejects_relabelled_samples_until_each_affected_workload_is_refreshed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(client_run, "RESULTS", tmp_path)
    monkeypatch.setattr(client_report, "results", tmp_path)
    versions = {"auragram": "1.2.3", "telethon": "2.0.0"}
    monkeypatch.setattr(client_report, "versions", versions)
    client_run.record_versions("events", versions, ["telethon"])
    client_run.record_versions("network", versions, versions)
    client_run.record_versions("replay", versions, versions)
    client_report.check_versions()
    versions["auragram"] = "1.2.4"
    client_run.record_versions("replay", versions, ["telethon"])
    client_run.record_versions("network", versions, versions)
    with pytest.raises(ValueError, match=r"replay.*auragram"):
        client_report.check_versions()
    client_run.record_versions("replay", versions, ["auragram"])
    client_report.check_versions()


@pytest.mark.parametrize("width", [1, 4])
def test_network_report_requires_both_transfer_directions(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, width: int
) -> None:
    monkeypatch.setattr(client_report, "results", tmp_path)
    path = tmp_path / "latency.jsonl"
    samples: list[dict[str, int | str]] = [
        {"sample": i, "key": f"client_{direction}_{width}", "MiB_s": rate + i, "cpu_us_per_rpc": 500}
        for direction, rate in [("download", 10), ("upload", 20)]
        for i in range(6)
    ]

    def write_samples(rows: list[dict[str, int | str]]) -> None:
        path.write_text("".join(json.dumps(row) + "\n" for row in [*rows, {"errors": []}]), encoding="utf-8")

    for incomplete in (samples[:6], samples[6:]):
        write_samples(incomplete)
        with pytest.raises(ValueError, match="client"):
            client_report.network(path.name)

    write_samples(samples)
    summary = client_report.network(path.name)
    assert summary[f"download{width}"]["client"] == 12.5
    assert summary[f"upload{width}"]["client"] == 22.5


def test_loop_lag_probe_skips_missed_cadences_instead_of_emitting_a_catch_up_storm() -> None:
    assert _advance_probe_target(target=1.0, observed=1.026, interval=0.01) == pytest.approx(1.03)
    assert _advance_probe_target(target=1.0, observed=1.001, interval=0.01) == pytest.approx(1.01)


def test_import_summary_reports_median_time_and_memory_across_fresh_processes() -> None:
    result = benchmark_imports.summarize(
        [
            {"seconds": 5.0, "retained_bytes": 20, "peak_bytes": 80, "raw_modules": ["b"]},
            {"seconds": 1.0, "retained_bytes": 40, "peak_bytes": 60, "raw_modules": ["a"]},
            {"seconds": 2.0, "retained_bytes": 10, "peak_bytes": 15, "raw_modules": ["a"]},
        ]
    )
    assert result["median_seconds"] == 2.0
    assert result["median_retained_bytes"] == 20
    assert result["median_peak_bytes"] == 60
    assert result["raw_modules"] == ["a", "b"]


def test_storage_report_separates_cold_warm_and_additional_traced_allocations(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    report_path = tmp_path / "session-storage.json"
    assert (
        benchmark_session_storage.main(["--mode", "smoke", "--peers", "3", "--runs", "1", "--json", str(report_path)])
        == 0
    )
    report = json.loads(report_path.read_text(encoding="utf-8"))
    assert json.loads(capsys.readouterr().out) == report
    assert report["schema"] == BENCHMARK_SCHEMA
    assert report["configuration"]["peers"] == 3
    assert report["sample_unit"] == "ms_per_operation"
    cases = {(row["backend"], row["cache_state"], row["name"]) for row in report["results"]}
    assert cases == {
        (backend, state, operation)
        for backend in ("memory", "sqlite")
        for state in ("cold", "warm")
        for operation in ("login_read", "cursor_commit", "sparse_peer_read", "sparse_peer_commit", "full_snapshot")
    }
    for row in report["results"]:
        assert row["statistics_ms"]["median"] == row["samples_ms"][0] >= 0
        trace = row["tracemalloc"]
        assert trace["peak_bytes"] >= trace["after_bytes"]
        assert trace["peak_bytes"] - trace["before_bytes"] == trace["additional_peak_bytes"] >= 0
    summary = benchmark_smoke_summary(tmp_path, label="local", outcome="success")
    for row in report["results"]:
        if row["name"] == "cursor_commit":
            context = f"{row['backend']} · {row['cache_state']} · 3 peers"
            assert f"({context}) | median {row['samples_ms'][0]:,.4f} ms/op" in summary


@pytest.mark.parametrize("flag", ["--peers", "--runs"])
def test_storage_benchmark_rejects_empty_workloads(flag: str) -> None:
    with pytest.raises(SystemExit):
        benchmark_session_storage.parse_args([flag, "0"], {})


def test_delivery_report_counts_public_messages_and_separates_loopback_latency_from_allocations(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    report_path = tmp_path / "delivery.json"
    args = ["--mode", "smoke", "--peers", "5", "--widths", "1", "3", "--pages", "4", "--runs", "2"]
    assert benchmark_delivery.main([*args, "--json", str(report_path)]) == 0
    report = json.loads(report_path.read_text(encoding="utf-8"))
    assert json.loads(capsys.readouterr().out) == report
    assert report["schema"] == BENCHMARK_SCHEMA
    assert report["sample_unit"] == "ms_per_operation"
    assert report["failures"] == []
    rows = {(row["name"], row["messages_per_operation"]): row for row in report["results"]}
    assert set(rows) == {("new_message", 1), ("new_message", 3), ("get_history", 4)}
    operations = report["warmup"] + 2 + 1
    summary = benchmark_smoke_summary(tmp_path, label="local", outcome="success")
    for (name, width), row in rows.items():
        assert row["peers"] == 5
        assert row["verified_messages"] == operations * width
        assert len(row["samples_ms"]) == 2
        assert row["statistics_ms"] == sample_statistics(row["samples_ms"])
        label = f"`{name}` (peers=5 · messages/op={width})"
        assert f"{label} | median {row['statistics_ms']['median']:,.4f} ms/op" in summary
        assert row["tracemalloc"]["peak_bytes"] >= row["tracemalloc"]["retained_bytes"] >= 0
        if name == "new_message":
            assert row["history_requests"] == 0
            assert row["saved_pts"] == 1 + width * operations
            assert row["saved_seq"] == 1 + operations
            for first, last in zip(row["first_handler_samples_ms"], row["samples_ms"], strict=True):
                assert 0 <= first <= last
                if width == 1:
                    assert first == last
        else:
            assert row["history_requests"] == operations
            assert row["saved_pts"] == row["saved_seq"] == 1
            assert row["first_handler_samples_ms"] is None


@pytest.mark.parametrize(("flag", "value"), [("--peers", "0"), ("--runs", "0"), ("--widths", "-1"), ("--pages", "0")])
def test_delivery_benchmark_rejects_invalid_workloads(flag: str, value: str) -> None:
    with pytest.raises(SystemExit):
        benchmark_delivery.parse_args([flag, value], {})


def test_sample_statistics_reports_hand_checked_percentiles() -> None:
    statistics = sample_statistics([1.0, 2.0, 3.0, 4.0, 100.0])

    assert statistics == {
        "count": 5,
        "min": 1.0,
        "max": 100.0,
        "mean": 22.0,
        "median": 3.0,
        "p50": 3.0,
        "p95": pytest.approx(80.8),
        "p99": pytest.approx(96.16),
    }


def test_benchmark_report_has_normalized_schema_and_redacts_feature_secrets() -> None:
    report = build_benchmark_report(
        benchmark="fixture",
        mode="smoke",
        warmup=2,
        samples=[1.0, 2.0, 3.0],
        unit="ms",
        configuration={"lanes": 2, "bot_token": "secret", "nested": {"api_hash": "secret"}},
        throughput={"bytes_per_second": 123.0},
        rss={"start_bytes": 10, "peak_bytes": 20, "end_bytes": 15},
        loop_lag={"enabled": False, "samples": 0},
        environment={"package_version": "0.1.0", "commit": "abc"},
    )

    assert report["schema"] == BENCHMARK_SCHEMA
    assert report["benchmark"] == "fixture"
    assert report["mode"] == "smoke"
    assert report["warmup"] == 2
    assert report["sample_unit"] == "ms"
    assert report["samples"] == [1.0, 2.0, 3.0]
    assert report["statistics"]["p95"] == pytest.approx(2.9)
    assert report["configuration"] == {"bot_token": "<redacted>", "lanes": 2, "nested": {"api_hash": "<redacted>"}}
    assert report["throughput"] == {"bytes_per_second": 123.0}
    assert report["rss"]["peak_bytes"] == 20
    assert report["environment"]["commit"] == "abc"


def test_write_benchmark_report_is_deterministic_and_creates_parent(tmp_path: Path) -> None:
    report = build_benchmark_report(
        benchmark="fixture",
        mode="full",
        warmup=0,
        samples=[3.0],
        unit="seconds",
        configuration={},
        environment={"package_version": "0.1.0"},
    )
    destination = tmp_path / "nested" / "report.json"

    write_benchmark_report(destination, report)

    assert destination.read_text(encoding="utf-8") == json.dumps(report, indent=2, sort_keys=True) + "\n"


def test_benchmark_smoke_summary_reports_timed_codec_cases(tmp_path: Path) -> None:
    write_benchmark_report(
        tmp_path / "lazy-raw-codec.json",
        {"class_identity": {"facade_is_shard": True}, "decode_full_100": {"median_ms": 1.25}},
    )
    (tmp_path / "imports.json").touch()
    (tmp_path / "runtime-paths.log").write_text(
        "media_download_8m: best=10.000ms median=12.531ms runs=10\nreplay_window_8192: median_ns_per_message=915.2\n",
        encoding="utf-8",
    )

    summary = benchmark_smoke_summary(tmp_path, label="linux-cp314", outcome="failure")

    assert "decode_full_100" in summary and "1.2500 ms" in summary
    assert "class_identity" not in summary
    assert "media_download_8m" in summary and "12.531 ms" in summary
    assert "replay_window_8192" in summary and "915.2 ns/message" in summary
    assert "Benchmark step: failure" in summary


def test_loop_lag_probe_lifecycle_reports_samples_and_callback_overhead(monkeypatch: pytest.MonkeyPatch) -> None:
    async def scenario() -> dict[str, Any]:
        sampled = asyncio.Event()

        def observed_cadence(*, target: float, observed: float, interval: float) -> float:
            sampled.set()
            return _advance_probe_target(target=target, observed=observed, interval=interval)

        monkeypatch.setattr(reporting, "_advance_probe_target", observed_cadence)
        probe = LoopLagProbe(interval_s=0.001, stall_threshold_s=0.005)
        await probe.start()
        async with asyncio.timeout(5):
            await sampled.wait()
        return await probe.stop()

    report = asyncio.run(scenario())

    assert report["enabled"] is True
    assert report["interval_ms"] == 1.0
    assert report["stall_threshold_ms"] == 5.0
    assert isinstance(report["samples"], int)
    assert report["samples"] > 0
    assert report["max_ms"] >= 0
    assert report["p50_ms"] >= 0
    assert report["p95_ms"] >= report["p50_ms"]
    assert report["p99_ms"] >= report["p95_ms"]
    assert report["callback_overhead_ns"]["count"] == report["samples"]


def test_loop_lag_probe_rejects_invalid_configuration() -> None:
    with pytest.raises(ValueError, match="interval_s"):
        LoopLagProbe(interval_s=0)
    with pytest.raises(ValueError, match="stall_threshold_s"):
        LoopLagProbe(interval_s=0.001, stall_threshold_s=-1)


def test_environment_distinguishes_running_loop_from_platform_preference(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(reporting, "_command_output", lambda command: None)
    monkeypatch.setattr(reporting.event_loop, "backend_name", lambda: "preferred-loop")
    monkeypatch.setattr(reporting.event_loop, "backend_version", lambda: "1.2.3")

    async def collect():
        loop = asyncio.get_running_loop()
        return reporting.collect_environment(), f"{type(loop).__module__}.{type(loop).__name__}"

    environment, actual = asyncio.run(collect())
    assert environment["event_loop"]["preferred_backend"] == "preferred-loop"
    assert environment["event_loop"]["running_backend"] == actual
    assert reporting.collect_environment()["event_loop"]["running_backend"] is None


class OfflineClient:
    def __init__(self, *, fail_upload: bool = False) -> None:
        self.media = Media(id=17, access_hash=23, file_reference=b"synthetic", dc_id=2, size=4, file_name="sample.bin")
        self.fail_upload = fail_upload
        self.upload_peers: list[str] = []
        self.history_peers: list[str] = []
        self.downloads = 0
        self.disconnected = False
        self.caption = ""

    async def send_file(self, peer: str, source: Path, **kwargs: Any) -> SimpleNamespace:
        self.upload_peers.append(peer)
        if self.fail_upload:
            raise RuntimeError("phone peer is not cached")
        assert await asyncio.to_thread(source.read_bytes) == b"data"
        self.caption = kwargs["caption"]
        await kwargs["progress"](4, 4)
        return SimpleNamespace(id=31, media=None)

    async def get_history(self, peer: str, *, limit: int) -> list[SimpleNamespace]:
        self.history_peers.append(peer)
        assert limit == 20
        return [SimpleNamespace(id=31, text=self.caption, media=self.media)]

    async def download_media(self, media: Media, target: Path | None, **kwargs: Any) -> MediaDownloadResult:
        assert media.id == 17
        assert target is None
        assert kwargs["limit"] == kwargs["total_size"] == 4
        self.downloads += 1
        await kwargs["progress"](4, 4)
        return MediaDownloadResult(bytes_downloaded=4, offset=0, destination=None, data=b"data")

    async def disconnect(self) -> None:
        self.disconnected = True


def install_offline_client(monkeypatch: pytest.MonkeyPatch, client: OfflineClient) -> None:
    def forbid_live_work(*_args: object, **_kwargs: object) -> None:
        raise AssertionError("offline privacy tests must not use credentials, sessions or Telegram")

    def require_offline_env(env: Mapping[str, str], *, actor: str) -> None:
        assert actor in {"user", "bot"}
        assert set(env) <= {
            "MINIPROTO_LIVE_BENCH_USER_PEER",
            "MINIPROTO_LIVE_BENCH_BOT_PEER",
            "MINIPROTO_LIVE_BENCH_BOT_FILE_ID",
        }

    async def authorize(actor: str, _args: object, env: Mapping[str, str]) -> OfflineClient:
        require_offline_env(env, actor=actor)
        return client

    for name in ("Client", "EncryptedSQLiteSessionStorage", "load_dotenv"):
        monkeypatch.setattr(benchmark, name, forbid_live_work)
    monkeypatch.setattr(benchmark, "require_live_env", require_offline_env)
    monkeypatch.setattr(benchmark, "authorized_client", authorize)


def report_args(tmp_path: Path, actor: str) -> Any:
    source = tmp_path / "source.bin"
    source.write_bytes(b"data")
    return benchmark.parse_args(
        [
            "--actor",
            actor,
            "--operation",
            "both",
            "--size",
            "4",
            "--file",
            str(source),
            "--download-destination",
            "memory",
            "--progress-interval",
            "0",
            "--json",
            str(tmp_path / "summary.json"),
        ],
        {},
    )


@pytest.mark.parametrize(
    ("actor", "peer", "expected_label"),
    [
        ("user", "+15550198276", "user:configured-peer"),
        ("bot", "+15550923481", "bot:configured-peer"),
        ("user", "@private_user_target", "user:configured-peer"),
        ("bot", "@private_bot_target", "bot:configured-peer"),
        ("user", "-1007654321987", "user:configured-peer"),
        ("bot", "-1008123456790", "bot:configured-peer"),
        ("user", "self", "self"),
        ("user", "Saved_Messages", "self"),
    ],
)
def test_transfer_reports_omit_configured_peers_but_preserve_rpc_targets(
    actor: str,
    peer: str,
    expected_label: str,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    client = OfflineClient()
    install_offline_client(monkeypatch, client)
    summaries: list[benchmark.BenchmarkSummary] = []
    print_summary = benchmark.print_summary

    def capture_summary(summary: benchmark.BenchmarkSummary) -> None:
        summaries.append(summary)
        print_summary(summary)

    monkeypatch.setattr(benchmark, "print_summary", capture_summary)
    args = report_args(tmp_path, actor)
    env = {f"MINIPROTO_LIVE_BENCH_{actor.upper()}_PEER": peer}

    assert asyncio.run(benchmark._run_benchmark(args, env, None)) == 0

    captured = capsys.readouterr()
    raw_json = (tmp_path / "summary.json").read_bytes()
    report = json.loads(raw_json)
    if expected_label != "self":
        assert peer not in captured.out + captured.err
        assert peer.encode() not in raw_json
    assert f"peer={expected_label}" in captured.out
    assert client.upload_peers == [peer]
    assert client.history_peers == [peer]
    assert client.downloads == 1
    assert client.disconnected
    assert [result.peer for result in summaries[0].results] == [expected_label, expected_label]
    assert [result["operation"] for result in report["results"]] == ["upload", "download"]
    for result in report["results"]:
        assert result["peer"] == expected_label
        assert result["bytes"] == 4
        assert result["media_dc_id"] == 2
        assert result["message_id"] == 31
        assert result["file_id"] == encode_file_id(client.media)
        assert result["transfer_mib_s"] == pytest.approx(4 / (1024 * 1024 * result["transfer_duration_s"]))


def test_failed_upload_does_not_print_confidential_peer(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    peer = "+15550741926"
    client = OfflineClient(fail_upload=True)
    install_offline_client(monkeypatch, client)
    args = report_args(tmp_path, "user")

    with pytest.raises(RuntimeError, match="phone peer is not cached"):
        asyncio.run(benchmark._run_benchmark(args, {"MINIPROTO_LIVE_BENCH_USER_PEER": peer}, None))

    captured = capsys.readouterr()
    assert "peer=user:configured-peer" in captured.out
    assert peer not in captured.out + captured.err
    assert client.upload_peers == [peer]
    assert client.disconnected
    assert not (tmp_path / "summary.json").exists()


def test_matrix_artifacts_capture_redacted_download_reports(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    peer = "+15550379824"
    client = OfflineClient()
    install_offline_client(monkeypatch, client)
    env = {"MINIPROTO_LIVE_BENCH_BOT_PEER": peer, "MINIPROTO_LIVE_BENCH_BOT_FILE_ID": encode_file_id(client.media)}
    monkeypatch.setattr(matrix.os, "environ", env)
    monkeypatch.setattr(matrix, "collect_environment", lambda: {"python": "offline"})
    matrix.prepare_run_directory(tmp_path, mode="smoke", resume=False)
    cell = matrix.MatrixCell(
        lanes=1, byte_window=4, chunk_size=512 * 1024, launch_stagger=True, destination="memory", warm=False, repeat=1
    )

    def execute_offline_child(
        command: list[str], *, check: bool, stdout: TextIO, stderr: int, env: dict[str, str]
    ) -> subprocess.CompletedProcess[str]:
        assert command[2] == "tools/bench/benchmark_live_media_limit.py"
        assert check is False
        assert stderr == subprocess.STDOUT
        args = benchmark.parse_args(command[3:], env)
        with redirect_stdout(stdout), redirect_stderr(stdout):
            result = asyncio.run(benchmark.run_benchmark(args, env))
        return subprocess.CompletedProcess(command, result)

    monkeypatch.setattr(matrix.subprocess, "run", execute_offline_child)

    status = matrix.run_matrix((cell,), tmp_path, execute=matrix.subprocess_executor, resume=False)

    assert status["completed"] == [cell.id]
    assert status["failed"] == []
    assert client.downloads == 1
    report = json.loads((tmp_path / "raw" / f"{cell.id}.json").read_text(encoding="utf-8"))
    assert report["results"][0]["peer"] == "bot:configured-peer"
    assert report["results"][0]["bytes"] == 4
    log = (tmp_path / "logs" / f"{cell.id}.log").read_text(encoding="utf-8")
    assert "bot.download:" in log
    for artifact in tmp_path.rglob("*"):
        if artifact.is_file():
            assert peer.encode() not in artifact.read_bytes()
