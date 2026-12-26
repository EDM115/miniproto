"""Fresh-interpreter import benchmarks with optional ``tracemalloc`` memory snapshots.

Each sample launches a fresh Python process and times a fixed import or access statement inside it. Reported seconds exclude process startup, optional ``tracemalloc`` setup and JSON output. The cold raw batch also excludes importing the two facades and TL runtime, so it measures the first resolution of the listed classes.
"""

from __future__ import annotations

import argparse
import json
import statistics
import subprocess
import sys
from collections.abc import Mapping, Sequence
from typing import Any

_RAW_BATCH = (
    "types.InputPeerUser",
    "types.InputPeerChat",
    "types.InputPeerChannel",
    "types.InputUser",
    "types.InputUserSelf",
    "types.PeerUser",
    "types.PeerChat",
    "types.PeerChannel",
    "types.InputDocumentFileLocation",
    "functions.UploadGetFile",
    "types.StorageFileUnknown",
    "types.UploadFile",
)
_RAW_BATCH_SETUP = "from miniproto.raw import functions, types; import miniproto.tl; import gc; gc.collect();"

CASES: Mapping[str, str] = {
    "import_miniproto": "import miniproto",
    "import_client": "from miniproto import Client, ClientConfig",
    "first_raw_attribute": "from miniproto.raw import types; types.InputPeerSelf",
    "first_decode": "from miniproto.tl import decode_object; decode_object(bytes.fromhex('c97ea07d'))",
    "cold_raw_batch": f"batch=({', '.join(_RAW_BATCH)})",
}


def summarize(samples: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Summarize child-process import samples using medians.

    Args:
        samples: JSON-compatible child outputs containing elapsed seconds and
            optional retained/peak ``tracemalloc`` bytes.

    Returns:
        Median timing in seconds, median memory counters in bytes, imported raw
        module names and the unmodified individual samples.

    Raises:
        statistics.StatisticsError: ``samples`` is empty.
        KeyError: A sample does not include ``seconds``.
    """
    raw_modules = sorted({module for sample in samples for module in sample.get("raw_modules", ())})
    return {
        "median_seconds": statistics.median(float(sample["seconds"]) for sample in samples),
        "median_retained_bytes": statistics.median(int(sample.get("retained_bytes", 0)) for sample in samples),
        "median_peak_bytes": statistics.median(int(sample.get("peak_bytes", 0)) for sample in samples),
        "raw_modules": raw_modules,
        "samples": list(samples),
    }


def measure_case(name: str, *, runs: int, tracemalloc_enabled: bool = False) -> list[dict[str, Any]]:
    """Measure one fixed import case in repeated clean subprocesses.

    Args:
        name: Key in :data:`CASES` identifying the exact child statement.
        runs: Number of independent interpreter launches.
        tracemalloc_enabled: Capture retained and peak allocation bytes when true.

    Returns:
        One decoded measurement mapping per subprocess run.

    Raises:
        KeyError: ``name`` is not a registered case.
        subprocess.CalledProcessError: A child interpreter fails.
        json.JSONDecodeError: A child does not emit its expected JSON payload.
    """
    setup = _RAW_BATCH_SETUP if name == "cold_raw_batch" else ""
    child_code = _child_code(CASES[name], tracemalloc_enabled=tracemalloc_enabled, setup=setup)
    samples: list[dict[str, Any]] = []
    for _run in range(runs):
        result = subprocess.run(  # noqa: S603 - executes the running interpreter with fixed arguments.
            [sys.executable, "-c", child_code], check=True, capture_output=True, text=True
        )
        samples.append(json.loads(result.stdout))
    return samples


def _child_code(statement: str, *, tracemalloc_enabled: bool, setup: str = "") -> str:
    """Generate the isolated timing program, with seconds and bytes as explicit units.

    Args:
        statement: Fixed import or access statement executed in each fresh child interpreter.
        tracemalloc_enabled: Whether the child starts tracemalloc and reports retained and peak bytes.
        setup: Optional fixed child setup performed before timing or allocation tracking.
    """
    trace_start = "import tracemalloc; tracemalloc.start();" if tracemalloc_enabled else ""
    memory_read = (
        "retained_bytes,peak_bytes=tracemalloc.get_traced_memory();"
        if tracemalloc_enabled
        else "retained_bytes=0;peak_bytes=0;"
    )
    return (
        "import json,sys,time;"
        f"{setup}"
        f"{trace_start}"
        "start=time.perf_counter();"
        f"{statement};"
        "seconds=time.perf_counter()-start;"
        f"{memory_read}"
        "print(json.dumps({"
        "'seconds':seconds,"
        "'retained_bytes':retained_bytes,"
        "'peak_bytes':peak_bytes,"
        "'raw_modules':sorted(name for name in sys.modules if name.startswith('miniproto.raw'))"
        "}))"
    )


def main(argv: Sequence[str] | None = None) -> int:
    """Run configured fresh-process import benchmarks and print JSON measurements.

    Args:
        argv: Optional CLI arguments; ``--runs`` defaults to ten child processes.

    Returns:
        Zero after printing the aggregate report.
    """
    parser = argparse.ArgumentParser(description="Benchmark fresh-process miniproto import paths.")
    parser.add_argument(
        "--runs", type=int, default=10, help="fresh interpreter processes measured per import case; defaults to 10"
    )
    args = parser.parse_args(argv)
    if args.runs < 1:
        parser.error("--runs must be at least one")
    results = {
        "runs": args.runs,
        "cases": {name: summarize(measure_case(name, runs=args.runs)) for name in CASES},
        "import_miniproto_tracemalloc": summarize(
            measure_case("import_miniproto", runs=args.runs, tracemalloc_enabled=True)
        ),
        "cold_raw_batch_classes": _RAW_BATCH,
        "cold_raw_batch_excludes": "Importing miniproto.raw.types, miniproto.raw.functions and miniproto.tl",
        "cold_raw_batch_tracemalloc": summarize(
            measure_case("cold_raw_batch", runs=args.runs, tracemalloc_enabled=True)
        ),
    }
    print(json.dumps(results, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
