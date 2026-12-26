"""Synthetic per-DC, multi-client and mixed media lane workloads.

The single-registry workload yields cooperatively after admission. The multi-client workload also supports delayed senders, a fixed number of service slots and a separate allocation measurement. The lane workload routes small foreground downloads alongside background parts through a client with delayed synthetic senders. All three run offline.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import math
import statistics
import time
import tracemalloc
from collections.abc import Sequence
from typing import Any

from miniproto import event_loop
from miniproto.media.scheduler import MEDIA_SCHEDULER_UNIT, MediaBudget, MediaSchedulerRegistry, MediaTransfer


async def run_scheduler_benchmark(
    *, transfers: int = 10, parts_per_transfer: int = 64, part_size: int = 512 * 1024, max_bytes: int = 8 * 1024 * 1024
) -> dict[str, Any]:
    """Run a deterministic concurrent scheduler workload and return accounting evidence.

    Args:
        transfers: Number of same-DC download transfers; defaults to 10.
        parts_per_transfer: Permit acquisitions performed by each transfer;
            defaults to 64.
        part_size: Bytes requested by every acquisition; defaults to 512 KiB.
        max_bytes: Per-direction scheduler byte-window limit; defaults to 8 MiB
            and must be at least :data:`MEDIA_SCHEDULER_UNIT`.

    Returns:
        Permit acquisitions per second, per-transfer results, competing grant imbalance, active/queued byte accounting, cross-DC/direction isolation and queued waiter cancellation cleanup.

    Raises:
        ValueError: If dimensions are non-positive or the byte limit is below one
            scheduler allocation unit.
        RuntimeError: If closing all handles leaves an idle scheduler registered.

    Notes:
        Transfers only yield cooperatively after acquiring permits and release
        immediately. This preserves a reproducible admission/fairness workload;
        it does not perform media network I/O or establish live acceptance.
    """
    if transfers <= 0 or parts_per_transfer <= 0 or part_size <= 0 or max_bytes < MEDIA_SCHEDULER_UNIT:
        raise ValueError("benchmark dimensions and limits must be positive")
    registry = MediaSchedulerRegistry(
        download_max_bytes=max_bytes,
        upload_max_bytes=max_bytes,
        download_small_limit=max(1, transfers),
        download_large_limit=max(1, transfers),
    )
    handles = [
        registry.open_transfer(dc_id=2, direction="download", total_size=parts_per_transfer * part_size)
        for _ in range(transfers)
    ]
    peak_active_bytes = 0
    started = time.perf_counter()
    transfer_results: list[dict[str, Any] | None] = [None] * transfers
    queue_wait_seconds: list[float] = []
    grant_order: list[str] = []
    observed_grants = [0] * transfers
    max_competing_grant_imbalance = 0

    async def run_transfer(index: int) -> None:
        """Acquire/release every part for one transfer and store its ordered result.

        Args:
            index: Position selecting this transfer's pre-opened scheduler handle.
        """
        nonlocal peak_active_bytes, max_competing_grant_imbalance
        handle = handles[index]
        transfer_started = time.perf_counter()
        transfer_wait_seconds = 0.0
        for _part in range(parts_per_transfer):
            wait_started = time.perf_counter()
            permit = await handle.acquire(part_size)
            wait_seconds = max(time.perf_counter() - wait_started, 0.0)
            grant_order.append(handle.transfer_id)
            observed_grants[index] += 1
            competing = [count for count in observed_grants if count < parts_per_transfer]
            if competing:
                max_competing_grant_imbalance = max(max_competing_grant_imbalance, max(competing) - min(competing))
            transfer_wait_seconds += wait_seconds
            queue_wait_seconds.append(wait_seconds)
            peak_active_bytes = max(peak_active_bytes, handle.scheduler_snapshot.active_bytes)
            await asyncio.sleep(0)
            permit.release()
        duration = max(time.perf_counter() - transfer_started, 1e-9)
        transfer_results[index] = {
            "transfer_id": handle.transfer_id,
            "requested_bytes": parts_per_transfer * part_size,
            "permits": parts_per_transfer,
            "duration_seconds": duration,
            "permits_per_second": parts_per_transfer / duration,
            "queue_wait_seconds": transfer_wait_seconds,
        }

    await asyncio.gather(*(run_transfer(index) for index in range(transfers)))
    duration = max(time.perf_counter() - started, 1e-9)
    primary_snapshot = handles[0].scheduler_snapshot

    isolation_blocker = registry.open_transfer(dc_id=2, direction="download", total_size=part_size)
    blocker = await isolation_blocker.acquire(max_bytes)
    other_dc = registry.open_transfer(dc_id=4, direction="download", total_size=part_size)
    upload = registry.open_transfer(dc_id=2, direction="upload", total_size=part_size)
    other_dc_permit, upload_permit = await asyncio.gather(other_dc.acquire(part_size), upload.acquire(part_size))
    different_dc_progressed = not other_dc_permit.released
    upload_progressed = not upload_permit.released
    other_dc_permit.release()
    upload_permit.release()

    cancelled_transfer = registry.open_transfer(dc_id=2, direction="download", total_size=part_size)
    cancelled_waiter = asyncio.create_task(cancelled_transfer.acquire(part_size))
    await asyncio.sleep(0)
    cancelled_waiter.cancel()
    cancellation_result = await asyncio.gather(cancelled_waiter, return_exceptions=True)
    queued_waiter_cancelled = isinstance(cancellation_result[0], asyncio.CancelledError)
    blocker.release()
    drained_snapshot = cancelled_transfer.scheduler_snapshot

    for handle in (*handles, isolation_blocker, other_dc, upload, cancelled_transfer):
        await handle.close()
    # All scheduler instances remove themselves when the final transfer closes;
    # zero registry entries proves both active and queued accounting drained.
    if registry.scheduler_count != 0:
        raise RuntimeError("scheduler benchmark leaked an idle scheduler")
    grants = tuple(primary_snapshot.grants_by_transfer.values())
    minimum_grants = min(grants, default=0)
    maximum_grants = max(grants, default=0)
    total_permits = transfers * parts_per_transfer
    charged_part_size = ((part_size + MEDIA_SCHEDULER_UNIT - 1) // MEDIA_SCHEDULER_UNIT) * MEDIA_SCHEDULER_UNIT
    allowed_competing_grant_imbalance = max(1, min(transfers, max_bytes // charged_part_size))
    failures = []
    if max_competing_grant_imbalance > allowed_competing_grant_imbalance:
        failures.append(
            {
                "type": "SchedulerFairnessError",
                "message": f"competing grant imbalance {max_competing_grant_imbalance} exceeded {allowed_competing_grant_imbalance}",
            }
        )
    loop = asyncio.get_running_loop()
    return {
        "schema": "miniproto.media-scheduler-benchmark.v2",
        "event_loop": {
            "preferred_backend": event_loop.backend_name(),
            "running_backend": f"{type(loop).__module__}.{type(loop).__name__}",
        },
        "workload": {
            "transfers": transfers,
            "parts_per_transfer": parts_per_transfer,
            "part_size": part_size,
            "max_bytes": max_bytes,
        },
        "aggregate": {
            "requested_bytes": total_permits * part_size,
            "permits": total_permits,
            "duration_seconds": duration,
            "permits_per_second": total_permits / duration,
        },
        "transfers": [item for item in transfer_results if item is not None],
        "fairness": {
            "max_competing_grant_imbalance": max_competing_grant_imbalance,
            "allowed_competing_grant_imbalance": allowed_competing_grant_imbalance,
            "completed_transfers_excluded": True,
            "grant_order": grant_order,
        },
        "accounting": {
            "minimum_grants": minimum_grants,
            "maximum_grants": maximum_grants,
            "grant_ratio": minimum_grants / maximum_grants if maximum_grants else 1.0,
            "grants_by_transfer": primary_snapshot.grants_by_transfer,
            "peak_active_bytes": peak_active_bytes,
            "configured_max_bytes": max_bytes,
            "active_bytes_after": drained_snapshot.active_bytes,
            "queued_bytes_after": drained_snapshot.queued_bytes,
            "queue_wait_seconds_total": sum(queue_wait_seconds),
            "queue_wait_seconds_max": max(queue_wait_seconds, default=0.0),
        },
        "isolation": {
            "different_dc_progressed_while_primary_full": different_dc_progressed,
            "upload_progressed_while_download_full": upload_progressed,
        },
        "cancellation": {
            "queued_waiter_cancelled": queued_waiter_cancelled,
            "leaked_bytes": drained_snapshot.active_bytes + drained_snapshot.queued_bytes,
        },
        "failures": failures,
    }


def _wait_summary(samples: list[float]) -> dict[str, float]:
    """Return median, nearest-rank p95 and maximum wait in seconds.

    Args:
        samples: Nonempty collection of measured wait times.
    """
    samples.sort()
    return {"p50": statistics.median(samples), "p95": samples[math.ceil(0.95 * len(samples)) - 1], "max": samples[-1]}


async def run_multi_client_benchmark(
    *,
    clients: int,
    transfers: int,
    parts_per_transfer: int,
    part_size: int,
    max_bytes: int,
    shared_max_bytes: int | None = None,
    hold_ms: float = 0,
    wire_slots: int | None = None,
    trace_allocations: bool = False,
) -> dict[str, Any]:
    """Measure independent registries with background traffic and one foreground probe stream.

    Each client opens the same number of background downloads on one DC. After they start, a foreground transfer on the first client requests one scheduler unit per part. Admission wait ends at the permit, time to service also includes the simulated sender queue. Throughput includes scheduling, the configured delay and measurement overhead. Allocation mode separately models one temporary part buffer per admitted request and includes scheduler, task and measurement allocations.

    Args:
        clients: Number of independent scheduler registries.
        transfers: Concurrent background transfers per client.
        parts_per_transfer: Acquisitions per background transfer and for the probe stream.
        part_size: Requested bytes per background part.
        max_bytes: Per-client download ceiling.
        shared_max_bytes: Optional combined ceiling for every client.
        hold_ms: Simulated service time per request in milliseconds, zero yields once.
        wire_slots: Maximum requests served simultaneously, omitted for independent delays.
        trace_allocations: Allocate mock part buffers and report the peak traced Python bytes in a separate run.

    Raises:
        ValueError: If a dimension is invalid or a charged request cannot fit.
        RuntimeError: If an allocation measurement would disturb another tracing session.
    """
    if min(clients, transfers, parts_per_transfer, part_size) <= 0 or not math.isfinite(hold_ms) or hold_ms < 0:
        raise ValueError("multi-client dimensions must be positive and the delay finite and nonnegative")
    if wire_slots is not None and wire_slots <= 0:
        raise ValueError("wire_slots must be positive")
    charge = ((part_size + MEDIA_SCHEDULER_UNIT - 1) // MEDIA_SCHEDULER_UNIT) * MEDIA_SCHEDULER_UNIT
    if charge > max_bytes or (shared_max_bytes is not None and charge > shared_max_bytes):
        raise ValueError("the rounded part must fit both byte limits")
    if trace_allocations and tracemalloc.is_tracing():
        raise RuntimeError("allocation measurement requires its own tracemalloc session")
    if trace_allocations:
        tracemalloc.start()
    delay = hold_ms / 1000
    slots = asyncio.Semaphore(wire_slots) if wire_slots is not None else None
    budget = MediaBudget(shared_max_bytes) if shared_max_bytes is not None else None
    registries = [
        MediaSchedulerRegistry(
            download_max_bytes=max_bytes,
            upload_max_bytes=max_bytes,
            download_small_limit=transfers + 1,
            download_large_limit=transfers + 1,
            budget=budget,
        )
        for _ in range(clients)
    ]
    background = [
        [registry.open_transfer(dc_id=2, direction="download", total_size=None, priority="background") for _ in range(transfers)]
        for registry in registries
    ]  # fmt: skip
    probe = registries[0].open_transfer(dc_id=2, direction="download", total_size=parts_per_transfer * MEDIA_SCHEDULER_UNIT)  # fmt: skip
    schedulers = [registry._schedulers[2, "download"] for registry in registries]
    admission: list[float] = []
    probe_admission: list[float] = []
    probe_service: list[float] = []
    first_grant = [0.0] * clients
    peak_active_bytes = 0

    async def transfer(handle: MediaTransfer, index: int | None) -> None:
        """Run one background download or the foreground probe.

        Args:
            handle: Registered transfer receiving charged permits.
            index: Client position for background work, omitted for the foreground probe.
        """
        nonlocal peak_active_bytes
        size = MEDIA_SCHEDULER_UNIT if index is None else part_size
        for _ in range(parts_per_transfer):
            requested = time.perf_counter()
            async with await handle.acquire(size):
                admitted = time.perf_counter()
                if index is None:
                    probe_admission.append(admitted - requested)
                else:
                    admission.append(admitted - requested)
                    if not first_grant[index]:
                        first_grant[index] = admitted - started
                # Count outstanding grants even when the recipient task has not resumed yet
                peak_active_bytes = max(peak_active_bytes, sum(owner._active_bytes for owner in schedulers))
                part = bytearray(size) if trace_allocations else None
                if slots is not None:
                    await slots.acquire()
                try:
                    if index is None:
                        probe_service.append(time.perf_counter() - requested)
                    await asyncio.sleep(delay)
                finally:
                    if slots is not None:
                        slots.release()
                    del part

    try:
        started = time.perf_counter()
        async with asyncio.TaskGroup() as group:
            for index, handles in enumerate(background):
                for handle in handles:
                    group.create_task(transfer(handle, index))
            await asyncio.sleep(0)
            group.create_task(transfer(probe, None))
        elapsed = max(time.perf_counter() - started, 1e-9)
        active_after = sum(owner._active_bytes for owner in schedulers)
        queued_after = sum(owner._queued_bytes for owner in schedulers)
        peak_traced = tracemalloc.get_traced_memory()[1] if trace_allocations else None
    finally:
        if trace_allocations:
            tracemalloc.stop()
        for registry in registries:
            await registry.close()
    failures = []
    if active_after or queued_after or (budget is not None and (budget.active_bytes or budget.queued_bytes)):
        failures.append({"type": "SchedulerLeak", "message": "media charges did not drain"})
    if peak_active_bytes > min(clients * max_bytes, shared_max_bytes or clients * max_bytes):
        failures.append({"type": "SchedulerOverflow", "message": "aggregate charged bytes exceeded the ceiling"})
    requested_bytes = parts_per_transfer * (clients * transfers * part_size + MEDIA_SCHEDULER_UNIT)
    loop = asyncio.get_running_loop()
    return {
        "schema": "miniproto.multi-client-scheduler-benchmark.v1",
        "event_loop": f"{type(loop).__module__}.{type(loop).__name__}",
        "workload": {
            "clients": clients,
            "background_transfers_per_client": transfers,
            "parts_per_transfer": parts_per_transfer,
            "part_size": part_size,
            "foreground_part_size": MEDIA_SCHEDULER_UNIT,
            "max_bytes": max_bytes,
            "shared_max_bytes": shared_max_bytes,
            "hold_ms": hold_ms,
            "wire_slots": wire_slots,
            "trace_allocations": trace_allocations,
        },
        "aggregate": {
            "requested_bytes": requested_bytes,
            "permits": len(admission) + len(probe_admission),
            "duration_seconds": elapsed,
            "permits_per_second": (len(admission) + len(probe_admission)) / elapsed,
            "mib_per_second": requested_bytes / elapsed / (1024 * 1024),
        },
        "wait_seconds": {
            "background_admission": _wait_summary(admission),
            "foreground_admission": _wait_summary(probe_admission),
            "foreground_to_service": _wait_summary(probe_service),
            "slowest_client_first_grant": max(first_grant),
        },
        "accounting": {
            "peak_active_bytes": peak_active_bytes,
            "active_bytes_after": active_after,
            "queued_bytes_after": queued_after,
            "traced_peak_bytes": peak_traced,
        },
        "failures": failures,
    }


async def run_lane_benchmark(
    *,
    lanes: int,
    transfers: int,
    parts_per_transfer: int,
    part_size: int,
    max_bytes: int,
    setup_ms: float = 100,
    hold_ms: float = 0,
    shared_max_bytes: int | None = None,
) -> dict[str, Any]:
    """Time eight independent 4 KiB probes alongside concurrent background downloads on one DC.

    Start with one warm connection. New senders wait before scheduler admission, then each RPC holds its permit for the same service delay. Probe time covers lane selection through reply validation. Total time also includes background work and task scheduling. The fixture reuses typed replies and excludes warmup, file I/O, encoding, encryption, sockets and shutdown.

    Args:
        lanes: Maximum number of senders in the shared download pool.
        transfers: Number of independent background downloads.
        parts_per_transfer: Sequential requests per background download.
        part_size: Background request size in bytes, a multiple of 4 KiB dividing 1 MiB.
        max_bytes: Per-DC download byte ceiling.
        setup_ms: Extra delay for each newly opened sender in milliseconds.
        hold_ms: Independent service delay per request in milliseconds, zero yields once.
        shared_max_bytes: Optional shared budget applied alongside the DC ceiling.
    """
    from miniproto import Client, ClientConfig, DCOption, InMemorySessionStorage, SessionRecord
    from miniproto.raw import functions, types

    probe_count = 8
    probe_size = 4096
    if min(lanes, transfers, parts_per_transfer, part_size) <= 0 or part_size % 4096 or (1024 * 1024) % part_size:
        raise ValueError("lane workload dimensions must be positive and part size must divide 1 MiB in 4 KiB units")
    if any(not math.isfinite(delay) or delay < 0 for delay in (setup_ms, hold_ms)):
        raise ValueError("sender delays must be finite and nonnegative")
    charge = max(MEDIA_SCHEDULER_UNIT, part_size)
    if max_bytes < charge or (shared_max_bytes is not None and shared_max_bytes < charge):
        raise ValueError("the rounded part must fit both byte limits")
    budget = MediaBudget(shared_max_bytes) if shared_max_bytes is not None else None
    record = SessionRecord(dc_id=2, dc_options=(DCOption(id=2, ip_address="127.0.0.1", port=443, media_only=True),))
    config = ClientConfig(
        api_id=1,
        api_hash="offline",
        session_storage=InMemorySessionStorage(record),
        auto_refresh_dc_options=False,
        media_download_max_in_flight_bytes_per_dc=max_bytes,
        media_download_large_queue_limit=transfers,
        media_budget=budget,
        media_idle_close=None,
    )
    bulk = types.InputDocumentFileLocation(id=1, access_hash=1, file_reference=b"", thumb_size="")
    small = types.InputDocumentFileLocation(id=2, access_hash=2, file_reference=b"", thumb_size="")
    bulk_response = types.UploadFile(type=types.StorageFileUnknown(), mtime=0, bytes=bytes(part_size))
    small_response = types.UploadFile(type=types.StorageFileUnknown(), mtime=0, bytes=b"p" * probe_size)
    latency: list[float] = []
    peak_active_bytes = 0

    class Sender:
        """Serve synthetic download responses and count work on this connection."""

        connection_initialized = True
        is_connected = True
        background_requests = 0
        probe_requests = 0

        async def request(self, body: object, **kwargs: Any) -> object:
            """Record a scheduled RPC and return the corresponding reusable payload after the delay.

            Args:
                body: Typed download request passed through the client.
                **kwargs: Sender options unused by this local fixture.
            """
            nonlocal peak_active_bytes
            if not isinstance(body, functions.UploadGetFile):
                raise TypeError("expected upload.getFile")
            peak_active_bytes = max(peak_active_bytes, owner._active_bytes)
            if body.location == small:
                self.probe_requests += 1
                result = small_response
            else:
                self.background_requests += 1
                result = bulk_response
            await asyncio.sleep(hold_ms / 1000)
            return result

        async def disconnect(self) -> None:
            """Mark the synthetic sender disconnected."""
            self.is_connected = False

    senders: list[Sender] = []

    async def build(_record: SessionRecord) -> Sender:
        """Simulate concurrent setup for each sender after the first.

        Args:
            _record: In-memory route used by the local client.
        """
        sender = Sender()
        senders.append(sender)
        if len(senders) > 1 and setup_ms:
            await asyncio.sleep(setup_ms / 1000)
        return sender

    async def download(handle: MediaTransfer, *, probe: bool) -> None:
        """Request the entire foreground file or each part of a background download.

        Args:
            handle: Independent transfer on the shared download scheduler.
            probe: Whether to record one foreground latency.
        """
        location, response = (small, small_response) if probe else (bulk, bulk_response)
        size = len(response.bytes)
        requested = time.perf_counter()
        for index in range(1 if probe else parts_per_transfer):
            request = functions.UploadGetFile(location=location, offset=index * size, limit=size)
            if await pool.invoke(request, media_transfer=handle) != response:
                raise RuntimeError("lane benchmark returned the wrong download")
        if probe:
            latency.append(time.perf_counter() - requested)

    client = Client(config, _updates_enabled=False)
    client._sender_factory = build
    async with client:
        pool = await client._get_media_pool(kind="download", lane_count=lanes, dc_id=2)
        await pool._lanes[0].ensure_sender()
        registry = client._media_schedulers
        background = [registry.open_transfer(dc_id=2, direction="download", total_size=None, priority="background") for _ in range(transfers)]  # fmt: skip
        probes = [registry.open_transfer(dc_id=2, direction="download", total_size=probe_size) for _ in range(probe_count)]  # fmt: skip
        owner = registry._schedulers[2, "download"]
        started = time.perf_counter()
        async with asyncio.TaskGroup() as group:
            for handle in background:
                group.create_task(download(handle, probe=False))
            await asyncio.sleep(0)
            for handle in probes:
                group.create_task(download(handle, probe=True))
        elapsed = max(time.perf_counter() - started, 1e-9)
        snapshot = background[0].scheduler_snapshot
        for handle in (*background, *probes):
            await handle.close()
    failures = []
    if snapshot.active_bytes or snapshot.queued_bytes or (budget is not None and (budget.active_bytes or budget.queued_bytes)):  # fmt: skip
        failures.append({"type": "SchedulerLeak", "message": "media charges did not drain"})
    if peak_active_bytes > min(max_bytes, shared_max_bytes or max_bytes) or len(senders) > lanes:
        failures.append({"type": "SchedulerOverflow", "message": "lane count or byte ceiling exceeded"})
    background_requests = transfers * parts_per_transfer
    bulk_counts = [sender.background_requests for sender in senders]
    probe_counts = [sender.probe_requests for sender in senders]
    if snapshot.grants != background_requests + probe_count or sum(bulk_counts) != background_requests or sum(probe_counts) != probe_count:  # fmt: skip
        failures.append({"type": "RequestCountMismatch", "message": "unexpected number of grants or sender requests"})
    requested_bytes = background_requests * part_size + probe_count * probe_size
    loop = asyncio.get_running_loop()
    return {
        "schema": "miniproto.media-lane-benchmark.v1",
        "event_loop": f"{type(loop).__module__}.{type(loop).__name__}",
        "workload": {
            "lanes": lanes,
            "initial_warm_lanes": 1,
            "background_transfers": transfers,
            "parts_per_transfer": parts_per_transfer,
            "part_size": part_size,
            "foreground_probes": probe_count,
            "probe_size": probe_size,
            "max_bytes": max_bytes,
            "shared_max_bytes": shared_max_bytes,
            "setup_ms": setup_ms,
            "hold_ms": hold_ms,
        },
        "aggregate": {
            "requested_bytes": requested_bytes,
            "permits": snapshot.grants,
            "duration_seconds": elapsed,
            "mib_per_second": requested_bytes / elapsed / (1024 * 1024),
        },
        "probe_latency_seconds": _wait_summary(latency),
        "lanes": {"new_senders": len(senders) - 1, "background_requests": bulk_counts, "probe_requests": probe_counts},
        "accounting": {
            "peak_active_bytes": peak_active_bytes,
            "active_bytes_after": snapshot.active_bytes,
            "queued_bytes_after": snapshot.queued_bytes,
        },
        "failures": failures,
    }


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """Parse deterministic scheduler workload dimensions from CLI arguments.

    Args:
        argv: Optional argument sequence; ``None`` uses process arguments.
    """
    parser = argparse.ArgumentParser(description="Run an offline per-DC, multi-client or mixed media lane workload")
    parser.add_argument("--transfers", type=int, default=10, help="simultaneous transfers per client, defaults to 10")
    parser.add_argument(
        "--parts-per-transfer",
        type=int,
        default=64,
        help="permit acquisitions simulated for each transfer; defaults to 64",
    )
    parser.add_argument(
        "--part-size", type=int, default=512 * 1024, help="requested bytes per synthetic part; defaults to 524288"
    )
    parser.add_argument(
        "--max-bytes", type=int, default=8 * 1024 * 1024, help="per-client DC byte ceiling, defaults to 8388608"
    )
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--clients", type=int, help="run a workload spanning this many independent registries")
    modes.add_argument("--lanes", type=int, help="mix background downloads and eight 4 KiB probes with one warm lane and this many total lanes")  # fmt: skip
    parser.add_argument("--setup-ms", type=float, help="setup delay for each additional sender with --lanes, defaults to 100 ms")  # fmt: skip
    parser.add_argument("--shared-max-bytes", type=int, help="optional aggregate ceiling across all clients")
    parser.add_argument("--wire-slots", type=int, help="maximum concurrent simulated services across clients")
    parser.add_argument("--hold-ms", type=float, default=0, help="simulated service delay per part in milliseconds")
    parser.add_argument("--trace-allocations", action="store_true", help="trace Python allocations with one mock part buffer per admitted request")  # fmt: skip
    args = parser.parse_args(argv)
    if args.clients is None and (args.wire_slots is not None or args.trace_allocations):
        parser.error("--wire-slots and --trace-allocations require --clients")
    if args.clients is None and args.lanes is None and (args.shared_max_bytes is not None or args.hold_ms):
        parser.error("--shared-max-bytes and --hold-ms require --clients or --lanes")
    if args.lanes is None and args.setup_ms is not None:
        parser.error("--setup-ms requires --lanes")
    return args


def main(argv: Sequence[str] | None = None) -> int:
    """Run the local scheduler workload, emit its JSON report and return success.

    Args:
        argv: Optional argument sequence forwarded to :func:`parse_args`.
    """
    args = parse_args(argv)
    workload = {
        "transfers": args.transfers,
        "parts_per_transfer": args.parts_per_transfer,
        "part_size": args.part_size,
        "max_bytes": args.max_bytes,
    }
    if args.lanes is not None:
        report = asyncio.run(run_lane_benchmark(lanes=args.lanes, setup_ms=100 if args.setup_ms is None else args.setup_ms, hold_ms=args.hold_ms, shared_max_bytes=args.shared_max_bytes, **workload))  # fmt: skip
    elif args.clients is None:
        report = asyncio.run(run_scheduler_benchmark(**workload))
    else:
        report = asyncio.run(run_multi_client_benchmark(clients=args.clients, shared_max_bytes=args.shared_max_bytes, wire_slots=args.wire_slots, hold_ms=args.hold_ms, trace_allocations=args.trace_allocations, **workload))  # fmt: skip
    print(json.dumps(report, sort_keys=True))
    return 1 if report["failures"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
