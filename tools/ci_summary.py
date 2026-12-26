"""Render GitHub Actions job summaries from existing release and benchmark reports."""

from __future__ import annotations

import argparse
import json
import os
import re
from collections.abc import Sequence
from pathlib import Path
from typing import Any


def _read_report(path: Path) -> dict[str, Any]:
    """Load a completed JSON report or return an empty mapping when unavailable.

    Args:
        path: Machine-readable report produced by an earlier workflow step.
    """
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def _number(value: float | int | None, *, digits: int = 2) -> str:
    """Format a numeric cell or show an em dash for a missing measurement.

    Args:
        value: Numeric measurement, if present.
        digits: Number of decimal places to show.
    """
    return "—" if value is None else f"{value:,.{digits}f}"


def release_summary(manifest_path: Path) -> str:
    """List distributions from a validated release candidate manifest.

    Args:
        manifest_path: Manifest written by the release artifact validator.
    """
    manifest = _read_report(manifest_path)
    if not manifest:
        return "## Release artifacts\n\nThe release manifest is unavailable."
    counts = manifest["counts"]
    lines = [
        f"## Release artifacts for {manifest['tag']}",
        "",
        f"**{counts['wheel']} wheels · {counts['sdist']} Python source distribution · {counts['crate']} Rust crate**",
        "",
        f"Source commit `{manifest['source_sha']}` · build run {manifest['run_id']} (attempt {manifest['run_attempt']})",
        "",
        "| Distribution | Kind | Size (bytes) |",
        "| --- | --- | ---: |",
    ]
    lines.extend(f"| `{item['name']}` | {item['kind']} | {item['size']:,} |" for item in manifest["artifacts"])
    lines.extend(("", "Full SHA-256 checksums and provenance are in `SHA256SUMS` and `release-manifest.json`."))
    return "\n".join(lines)


def live_media_summary(directory: Path, *, label: str, outcome: str) -> str:
    """Show measured transfer rates or the matrix comparison without copying account identifiers.

    Args:
        directory: Output directory for the live benchmark run.
        label: Runner name used in the job summary heading.
        outcome: GitHub Actions result for the benchmark step.
    """
    lines = [f"## Live media benchmark ({label})", "", f"**Benchmark step: {outcome}**", ""]
    matrix = _read_report(directory / "matrix/aggregate.json")
    smoke = _read_report(directory / "summary.json")
    if matrix:
        counts = matrix["summary"]
        lines.append(
            f"Matrix cells: **{counts['completed']} completed**, **{counts['failed']} failed**, {counts['total']} total."
        )
        comparison = directory / "matrix/comparison.md"
        if counts["completed"] and comparison.is_file():
            table = comparison.read_text(encoding="utf-8").split("\n\n", 1)[-1].strip()
            lines.extend(("", "<details><summary>Results for completed cells</summary>", "", table, "", "</details>"))
        if matrix["failures"]:
            lines.extend(("", "See `matrix/aggregate.json` and the cell logs for failure details."))
    elif smoke:
        lines.extend(
            (
                f"Event loop: `{smoke['event_loop_backend']}` · native extension: {'available' if smoke['native_available'] else 'unavailable'}",
                "",
            )
        )
        if results := smoke["results"]:
            lines.extend(
                (
                    "| Actor | Operation | Repeat | Bytes | Duration (s) | Overall (MiB/s) | Transfer (MiB/s) |",
                    "| --- | --- | ---: | ---: | ---: | ---: | ---: |",
                )
            )
            for transfer in results:
                lines.append(
                    f"| {transfer['actor']} | {transfer['operation']} | {transfer['repeat_index']} | {transfer['bytes']:,} | "
                    f"{_number(transfer['duration_s'])} | {_number(transfer['overall_mib_s'])} | {_number(transfer['transfer_mib_s'])} |"
                )
        else:
            lines.append("No measured transfers were recorded.")
        lag = smoke.get("loop_lag") or {}
        if lag.get("samples"):
            lines.extend(
                ("", f"Event-loop lag: {_number(lag.get('p95_ms'))} ms p95, {_number(lag.get('max_ms'))} ms max.")
            )
    else:
        lines.append("No benchmark report was produced. See the benchmark step log for details.")
    return "\n".join(lines)


def benchmark_smoke_summary(directory: Path, *, label: str, outcome: str) -> str:
    """Summarize the deterministic benchmark gates for one platform and ABI.

    Args:
        directory: Output directory containing the smoke reports and logs.
        label: Platform, architecture and ABI used in the job summary heading.
        outcome: GitHub Actions result for the benchmark step.
    """
    lines = [f"## Benchmark smoke ({label})", "", f"**Benchmark step: {outcome}**", ""]
    environment = _read_report(directory / "environment.json")
    if environment:
        lines.extend((f"Python {environment['python_version']} · ABI `{environment['python_abi']}`", ""))
    lines.extend(("| Benchmark | Result |", "| --- | --- |"))
    for name in ("runtime-acceptance", "native-fallback", "session-crypto", "tl-fast-paths", "transport-framing"):
        report = _read_report(directory / f"{name}.json")
        if report:
            result = f"{len(report['failures'])} failure(s)"
            if statistics := report.get("statistics"):
                result += f" · median {_number(statistics['median'], digits=4)} {report['sample_unit']}"
        else:
            result = "Report unavailable"
        lines.append(f"| {name} | {result} |")
    for name in ("delivery", "session-storage"):
        report = _read_report(directory / f"{name}.json")
        if not report:
            lines.append(f"| {name} | Report unavailable |")
            continue
        lines.append(f"| {name} | {len(report['failures'])} failure(s) · {len(report['results'])} cases |")
        for case in report["results"]:
            if name == "delivery":
                context = f"peers={case['peers']:,} · messages/op={case['messages_per_operation']}"
            elif case["name"] == "cursor_commit":
                context = f"{case['backend']} · {case['cache_state']} · {report['configuration']['peers']:,} peers"
            else:
                continue
            median = _number(case["statistics_ms"]["median"], digits=4)
            lines.append(f"| `{case['name']}` ({context}) | median {median} ms/op |")
    if scheduler := _read_report(directory / "media-scheduler.json"):
        aggregate = scheduler["aggregate"]
        rate = aggregate.get("permits_per_second")
        if rate is None and aggregate.get("duration_seconds", 0) > 0:
            workload = scheduler["workload"]
            rate = workload["transfers"] * workload["parts_per_transfer"] / aggregate["duration_seconds"]
        lines.append(f"| Media scheduler | {len(scheduler['failures'])} failure(s) · {_number(rate)} permits/s |")
    runtime_log = directory / "runtime-paths.log"
    if runtime_log.is_file():
        for line in runtime_log.read_text(encoding="utf-8").splitlines():
            if batch := re.fullmatch(r"(\w+): best=[\d.]+ms median=([\d.]+)ms runs=\d+", line):
                lines.append(f"| `{batch[1]}` | median {batch[2]} ms |")
            elif replay := re.fullmatch(r"(replay_window_\d+): median_ns_per_message=([\d.]+)", line):
                lines.append(f"| `{replay[1]}` | median {replay[2]} ns/message |")
    if imports := _read_report(directory / "imports.json"):
        for case, stats in imports["cases"].items():
            lines.append(f"| `{case}` | median {_number(stats['median_seconds'] * 1000)} ms |")
    if codec := _read_report(directory / "lazy-raw-codec.json"):
        for case, stats in codec.items():
            if "median_ms" in stats:
                lines.append(f"| `{case}` | median {_number(stats['median_ms'], digits=4)} ms |")
    lines.extend(("", "See the benchmark artifact for complete reports and logs."))
    return "\n".join(lines)


def main(argv: Sequence[str] | None = None) -> int:
    """Append a report summary to the runner's Markdown file.

    Args:
        argv: Optional command-line arguments for the selected report.
    """
    parser = argparse.ArgumentParser(
        description="Render a GitHub Actions job summary from an existing result artifact."
    )
    parser.add_argument("kind", choices=("release", "live-media", "benchmark-smoke"), help="Report format to render")
    parser.add_argument("path", type=Path, help="Release manifest or benchmark report directory")
    parser.add_argument("--label", default="local", help="Runner or platform/ABI label")
    parser.add_argument(
        "--outcome",
        default="success",
        choices=("success", "failure", "cancelled", "skipped"),
        help="Benchmark step result",
    )
    args = parser.parse_args(argv)
    if args.kind == "release":
        summary = release_summary(args.path)
    else:
        render = live_media_summary if args.kind == "live-media" else benchmark_smoke_summary
        summary = render(args.path, label=args.label, outcome=args.outcome)
    with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a", encoding="utf-8", newline="\n") as target:
        target.write(summary + "\n\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
