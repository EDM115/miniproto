"""Measure cold and warm client storage operations on synthetic, isolated sessions.

Every cold operation opens a fresh cache over a seeded backend. SQLite includes opening and authenticating the database, including key derivation, with no attempt to evict the OS file cache. Warm samples reuse the handle and its client cache. Timing excludes fixture construction, verification and memory tracing. Separate tracemalloc runs report live Python allocations before and after the operation as well as additional peak allocations, excluding native SQLite, crypto and filesystem memory.
"""

from __future__ import annotations

import argparse
import gc
import json
import os
import shutil
import sqlite3
import tempfile
import time
import tracemalloc
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, replace
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from miniproto import event_loop
from miniproto.session.cache import _CachedSessionStorage
from miniproto.session.models import (
    AuthKey,
    DCOption,
    PeerCacheEntry,
    SessionRecord,
    UpdateState,
    UserIdentity,
    session_record_from_mapping,
)
from miniproto.session.storage import EncryptedSQLiteSessionStorage, InMemorySessionStorage
from tools.bench.reporting import build_benchmark_report, sample_statistics, write_benchmark_report

_OPERATIONS = ("login_read", "cursor_commit", "sparse_peer_read", "sparse_peer_commit", "full_snapshot")
_KEY = bytes(range(32))
_TIMESTAMP = datetime(2026, 1, 1, tzinfo=UTC)


def parse_args(argv: Sequence[str] | None = None, env: Mapping[str, str] | None = None) -> argparse.Namespace:
    """Parse synthetic fixture size, retained runs and reporting options.

    Args:
        argv: CLI tokens, or None to read the process command line.
        env: Benchmark defaults, or None to read the process environment.
    """
    values = os.environ if env is None else env
    parser = argparse.ArgumentParser(
        description="Compare isolated synthetic in-memory and encrypted SQLite session operations"
    )
    parser.add_argument(
        "--mode",
        choices=("smoke", "full"),
        default=values.get("MINIPROTO_BENCH_MODE", "smoke"),
        help="choose small smoke or larger full workload defaults",
    )
    parser.add_argument(
        "--peers", type=int, help="number of synthetic peers, default 256 in smoke mode or 10000 in full mode"
    )
    parser.add_argument(
        "--runs",
        type=int,
        default=values.get("MINIPROTO_BENCH_RUNS") or None,
        help="retained samples per case, default 3 in smoke mode or 10 in full mode",
    )
    parser.add_argument(
        "--backend",
        choices=("both", "memory", "sqlite"),
        default="both",
        help="storage backend to measure, default both",
    )
    parser.add_argument(
        "--memory",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="collect separate Python allocation measurements, enabled by default",
    )
    parser.add_argument(
        "--json",
        type=Path,
        default=values.get("MINIPROTO_BENCH_JSON") or None,
        help="optional JSON report file, default MINIPROTO_BENCH_JSON",
    )
    args = parser.parse_args(argv)
    if args.runs is None:
        args.runs = 3 if args.mode == "smoke" else 10
    if args.peers is None:
        args.peers = 256 if args.mode == "smoke" else 10_000
    if args.runs < 1 or args.peers < 1:
        parser.error("--runs and --peers must be positive")
    return args


def _fixture(count: int) -> SessionRecord:
    """Build deterministic login, routing, metadata and user records without real credentials.

    Args:
        count: Number of cached user identities.
    """
    peers = tuple(
        PeerCacheEntry(
            id=index,
            kind="user",
            access_hash=100_000 + index,
            username=f"user{index}",
            updated_at=_TIMESTAMP,
            raw={"first_name": str(index), "usernames": [f"alias{index}"]},
        )
        for index in range(1, count + 1)
    )
    return SessionRecord(
        dc_id=2,
        auth_key=AuthKey(dc_id=2, key=bytes(256), created_at=_TIMESTAMP),
        dc_options=(DCOption(id=2, ip_address="127.0.0.1", port=443),),
        user=UserIdentity(id=1, username="user1"),
        update_state=UpdateState(date=_TIMESTAMP),
        peers=peers,
        metadata={"nested": {"value": b"synthetic"}, "cursor": 0},
    )


@dataclass(frozen=True, slots=True)
class _Case:
    """One operation on a seeded backend with a deterministic target peer.

    Attributes:
        backend: Memory or encrypted SQLite.
        name: Operation whose elapsed time is sampled.
        record: Unmodified fixture used for setup and independent result checks.
        directory: Disposable directory containing the encrypted seed database.
        peer_id: Middle peer selected for sparse reads and updates.
    """

    backend: str
    name: str
    record: SessionRecord
    directory: Path
    peer_id: int

    def open(self) -> _CachedSessionStorage:
        """Create a fresh client cache with a fully populated backend outside the timed interval."""
        if self.backend == "memory":
            return _CachedSessionStorage(InMemorySessionStorage(self.record))
        path = self.directory / "run.sqlite"
        shutil.copyfile(self.directory / "seed.sqlite", path)
        return _CachedSessionStorage(EncryptedSQLiteSessionStorage(path, key=_KEY))

    def advance(self, payload: Mapping[str, Any] | None) -> SessionRecord:
        """Atomically advance one cursor and its corresponding metadata.

        Args:
            payload: Latest authorized session fields supplied by the backend.
        """
        record = session_record_from_mapping(payload or {})
        pts = record.update_state.pts + 1
        return replace(
            record, update_state=replace(record.update_state, pts=pts), metadata={**record.metadata, "cursor": pts}
        )

    def edit_peer(self, payload: Mapping[str, Any] | None) -> SessionRecord:
        """Change one access hash and alternate the serialized size of that peer's raw metadata.

        Args:
            payload: Authorized session fields and at least the requested peer.
        """
        record = session_record_from_mapping(payload or {})
        updated = []
        for peer in record.peers:
            if peer.id == self.peer_id and peer.kind == "user":
                access_hash = (peer.access_hash or 0) + 1
                name = "longer synthetic name" if access_hash % 2 else "short"
                peer = replace(peer, access_hash=access_hash, raw={**(peer.raw or {}), "first_name": name})
            updated.append(peer)
        return replace(record, peers=tuple(updated))

    async def perform(self, cache: _CachedSessionStorage) -> None:
        """Run exactly one operation, discarding read snapshots after checking their target.

        Args:
            cache: Client wrapper over a seeded memory or encrypted database backend.
        """
        if self.name == "login_read":
            login = session_record_from_mapping(await cache._load_without_peers() or {})
            if login.auth_key != self.record.auth_key or login.user != self.record.user:
                raise RuntimeError("incorrect login snapshot")
        elif self.name == "cursor_commit":
            await cache._commit_update(self.advance, preserve_peers=True)
        elif self.name == "sparse_peer_read":
            payload = await cache._load_with_peers({("user", self.peer_id), ("self", self.peer_id)})
            record = session_record_from_mapping(payload or {})
            if record.peers != (self.record.peers[self.peer_id - 1],):
                raise RuntimeError("incorrect sparse peer snapshot")
        elif self.name == "sparse_peer_commit":
            await cache._commit_update(
                self.edit_peer, preserve_peers=False, peer_keys={("user", self.peer_id), ("self", self.peer_id)}
            )
        elif self.name == "full_snapshot":
            snapshot = await cache.load()
            if snapshot is None or len(snapshot["peers"]) != len(self.record.peers):
                raise RuntimeError("incomplete full snapshot")
        else:
            raise ValueError(f"unknown benchmark case {self.name}")

    async def verify(self, cache: _CachedSessionStorage, count: int) -> None:
        """Check the complete cached and persisted state outside the timed region.

        Args:
            cache: Client wrapper after all measured operations on its backend.
            count: Number of operations, including discarded warmups, since opening this handle.
        """
        expected = self.record
        if self.name == "cursor_commit":
            expected = replace(
                expected,
                update_state=replace(expected.update_state, pts=count),
                metadata={**expected.metadata, "cursor": count},
            )
        elif self.name == "sparse_peer_commit":
            peers = list(expected.peers)
            peer = peers[self.peer_id - 1]
            access_hash = 100_000 + self.peer_id + count
            name = "longer synthetic name" if access_hash % 2 else "short"
            peers[self.peer_id - 1] = replace(
                peer, access_hash=access_hash, raw={"first_name": name, "usernames": [f"alias{self.peer_id}"]}
            )
            expected = replace(expected, peers=tuple(peers))
        committed = await cache._storage.load()
        if session_record_from_mapping(committed or {}) != expected or await cache.load() != committed:
            raise RuntimeError(f"{self.backend} {self.name} did not preserve the expected session")


async def _time_case(case: _Case, *, cold: bool, warmup: int, runs: int) -> list[float]:
    """Collect wall-clock milliseconds for successive operations or independently opened handles.

    Args:
        case: Fixed backend, operation and fixture.
        cold: Use a new backend and wrapper for each sample.
        warmup: Number of initial measurements to discard.
        runs: Number of retained measurements.
    """
    samples = []
    total = warmup + runs
    for _ in range(total if cold else 1):
        cache = case.open()
        count = 1 if cold else total
        try:
            for _ in range(count):
                started = time.perf_counter_ns()
                await case.perform(cache)
                samples.append((time.perf_counter_ns() - started) / 1_000_000)
            await case.verify(cache, count)
        finally:
            await cache.close()
    return samples[warmup:]


async def _memory_case(case: _Case, *, cold: bool, warmup: int) -> dict[str, int]:
    """Trace a separate operation with setup and warm state counted in the retained baseline.

    Args:
        case: Fixed backend, operation and fixture.
        cold: Measure the first operation on a new handle.
        warmup: Number of operations to perform before tracing the warm operation peak.
    """
    if tracemalloc.is_tracing():
        raise RuntimeError("use --no-memory when another profiler already owns tracemalloc")
    gc.collect()
    cache = None
    tracemalloc.start()
    try:
        cache = case.open()
        for _ in range(0 if cold else warmup):
            await case.perform(cache)
        gc.collect()
        before = tracemalloc.get_traced_memory()[0]
        tracemalloc.reset_peak()
        await case.perform(cache)
        after, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
        if cache is not None:
            await cache.close()
    return {"before_bytes": before, "after_bytes": after, "peak_bytes": peak, "additional_peak_bytes": peak - before}


async def _run(args: argparse.Namespace) -> dict[str, Any]:
    """Run isolated storage cases and build the shared benchmark report.

    Args:
        args: Validated CLI configuration.
    """
    record = _fixture(args.peers)
    warmup = 1 if args.mode == "smoke" else 3
    backends = ("memory", "sqlite") if args.backend == "both" else (args.backend,)
    results = []
    with tempfile.TemporaryDirectory(prefix="miniproto-storage-") as directory:
        path = Path(directory)
        if "sqlite" in backends:
            seed = EncryptedSQLiteSessionStorage(path / "seed.sqlite", key=_KEY)
            try:
                await seed.save(record)
            finally:
                await seed.close()
        for name in _OPERATIONS:
            for backend in backends:
                case = _Case(backend, name, record, path, (args.peers + 1) // 2)
                for cold in (True, False):
                    samples = await _time_case(case, cold=cold, warmup=warmup, runs=args.runs)
                    results.append(
                        {
                            "name": name,
                            "backend": backend,
                            "cache_state": "cold" if cold else "warm",
                            "runs": args.runs,
                            "samples_ms": samples,
                            "statistics_ms": sample_statistics(samples),
                            "tracemalloc": await _memory_case(case, cold=cold, warmup=warmup) if args.memory else None,
                        }
                    )
    return build_benchmark_report(
        benchmark="session_storage",
        mode=args.mode,
        warmup=warmup,
        unit="ms_per_operation",
        samples=(),
        configuration={
            "peers": args.peers,
            "runs": args.runs,
            "backends": backends,
            "sqlite_version": sqlite3.sqlite_version,
            "cold": "Fresh cache and seeded backend per sample. SQLite includes key derivation. The OS file cache is not flushed.",
            "warm": "Repeated operations on the same cache and backend after excluded warmups.",
            "timing": "One awaited operation including read validation or durable commit. Fixture setup, final state verification and allocation tracing are excluded.",
            "memory": args.memory,
            "allocation_scope": "Separate tracemalloc trial. Before and after include traced backend and cache state, including retained peer data. Additional peak is relative to before. Fixture objects, native allocations, SQLite page cache and OS memory are excluded.",
        },
        results=results,
    )


def main(argv: Sequence[str] | None = None) -> int:
    """Print a schema-v1 benchmark report and optionally write it to disk.

    Args:
        argv: CLI tokens, or None to read the process command line.
    """
    args = parse_args(argv)
    report = event_loop.run(_run(args))
    if args.json is not None:
        write_benchmark_report(args.json, report)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
