from __future__ import annotations

import asyncio
import hashlib
from collections.abc import Callable
from contextlib import AsyncExitStack
from typing import Any, cast

import pytest

import miniproto.client as client_module
from miniproto import Client, InMemorySessionStorage
from miniproto.client import _MediaInvokeContext
from miniproto.config import ClientConfig
from miniproto.crypto.mtproto import media_ctr_crypt
from miniproto.errors import BadRequest, ClientDisconnected, FloodWait
from miniproto.invoke import MethodFloodWaitCache
from miniproto.media import download_file
from miniproto.media.scheduler import MEDIA_SCHEDULER_UNIT, MediaBudget, MediaSchedulerRegistry, MediaTransfer
from miniproto.raw import functions, types


def test_scheduler_enforces_byte_cap_and_round_robin_progress() -> None:
    async def run() -> None:
        registry = MediaSchedulerRegistry(
            download_max_bytes=2 * MEDIA_SCHEDULER_UNIT, upload_max_bytes=MEDIA_SCHEDULER_UNIT
        )
        first = registry.open_transfer(dc_id=2, direction="download", total_size=1024)
        second = registry.open_transfer(dc_id=2, direction="download", total_size=1024)
        first_permit = await first.acquire(2 * MEDIA_SCHEDULER_UNIT)
        first_waiter = asyncio.create_task(first.acquire(2 * MEDIA_SCHEDULER_UNIT))
        second_waiter = asyncio.create_task(second.acquire(2 * MEDIA_SCHEDULER_UNIT))
        await asyncio.sleep(0)

        assert not first_waiter.done()
        assert not second_waiter.done()
        assert first.scheduler_snapshot.active_bytes == 2 * MEDIA_SCHEDULER_UNIT

        first_permit.release()
        second_permit = await asyncio.wait_for(second_waiter, 0.1)
        assert not first_waiter.done()
        assert second.scheduler_snapshot.active_bytes == 2 * MEDIA_SCHEDULER_UNIT

        second_permit.release()
        next_first_permit = await asyncio.wait_for(first_waiter, 0.1)
        next_first_permit.release()
        await first.close()
        await second.close()
        assert registry.scheduler_count == 0

    asyncio.run(run())


def test_scheduler_uses_remaining_byte_capacity_while_another_transfer_is_active() -> None:
    async def run() -> None:
        registry = MediaSchedulerRegistry(
            download_max_bytes=4 * MEDIA_SCHEDULER_UNIT, upload_max_bytes=MEDIA_SCHEDULER_UNIT, download_small_limit=2
        )
        first = registry.open_transfer(dc_id=2, direction="download", total_size=1024)
        second = registry.open_transfer(dc_id=2, direction="download", total_size=1024)
        first_permit = await first.acquire(2 * MEDIA_SCHEDULER_UNIT)
        second_permit = await asyncio.wait_for(second.acquire(2 * MEDIA_SCHEDULER_UNIT), 0.1)
        assert first.scheduler_snapshot.active_bytes == 4 * MEDIA_SCHEDULER_UNIT
        first_permit.release()
        second_permit.release()
        await first.close()
        await second.close()

    asyncio.run(run())


def test_scheduler_foreground_precedes_background_without_starving_it() -> None:
    async def run() -> None:
        registry = MediaSchedulerRegistry(
            download_max_bytes=MEDIA_SCHEDULER_UNIT, upload_max_bytes=MEDIA_SCHEDULER_UNIT
        )
        blocker = registry.open_transfer(dc_id=2, direction="download", total_size=1024)
        foreground = registry.open_transfer(dc_id=2, direction="download", total_size=1024)
        background = registry.open_transfer(dc_id=2, direction="download", total_size=1024, priority="background")
        blocker_permit = await blocker.acquire(MEDIA_SCHEDULER_UNIT)
        background_waiter = asyncio.create_task(background.acquire(MEDIA_SCHEDULER_UNIT))
        foreground_waiter = asyncio.create_task(foreground.acquire(MEDIA_SCHEDULER_UNIT))
        await asyncio.sleep(0)

        blocker_permit.release()
        foreground_permit = await asyncio.wait_for(foreground_waiter, 0.1)
        assert not background_waiter.done()

        for _ in range(8):
            next_foreground = asyncio.create_task(foreground.acquire(MEDIA_SCHEDULER_UNIT))
            await asyncio.sleep(0)
            foreground_permit.release()
            await asyncio.sleep(0)
            if background_waiter.done():
                break
            foreground_permit = await asyncio.wait_for(next_foreground, 0.1)
        else:
            pytest.fail("background transfer did not receive a bounded fairness grant")

        if not next_foreground.done():
            next_foreground.cancel()
            await asyncio.gather(next_foreground, return_exceptions=True)
        background_permit = await background_waiter
        background_permit.release()
        if not foreground_permit.released:
            foreground_permit.release()
        await blocker.close()
        await foreground.close()
        await background.close()

    asyncio.run(run())


def test_scheduler_separates_dcs_directions_and_download_size_classes() -> None:
    async def run() -> None:
        registry = MediaSchedulerRegistry(
            download_max_bytes=2 * MEDIA_SCHEDULER_UNIT,
            upload_max_bytes=MEDIA_SCHEDULER_UNIT,
            download_small_limit=1,
            download_large_limit=1,
        )
        small = registry.open_transfer(dc_id=2, direction="download", total_size=1024)
        other_small = registry.open_transfer(dc_id=2, direction="download", total_size=1024)
        large = registry.open_transfer(dc_id=2, direction="download", total_size=20 * 1024 * 1024)
        other_dc = registry.open_transfer(dc_id=4, direction="download", total_size=1024)
        upload = registry.open_transfer(dc_id=2, direction="upload", total_size=1024)

        small_permit = await small.acquire(MEDIA_SCHEDULER_UNIT)
        other_small_waiter = asyncio.create_task(other_small.acquire(MEDIA_SCHEDULER_UNIT))
        large_waiter = asyncio.create_task(large.acquire(MEDIA_SCHEDULER_UNIT))
        await asyncio.sleep(0)
        assert not other_small_waiter.done()
        large_permit = await asyncio.wait_for(large_waiter, 0.1)

        other_dc_permit, upload_permit = await asyncio.gather(
            other_dc.acquire(MEDIA_SCHEDULER_UNIT), upload.acquire(MEDIA_SCHEDULER_UNIT)
        )
        other_dc_permit.release()
        upload_permit.release()
        small_permit.release()
        other_small_permit = await asyncio.wait_for(other_small_waiter, 0.1)
        large_permit.release()
        other_small_permit.release()
        for transfer in (small, other_small, large, other_dc, upload):
            await transfer.close()

    asyncio.run(run())


def test_scheduler_cancellation_and_rebind_leak_no_permits_or_idle_schedulers() -> None:
    async def run() -> None:
        registry = MediaSchedulerRegistry(
            download_max_bytes=MEDIA_SCHEDULER_UNIT, upload_max_bytes=MEDIA_SCHEDULER_UNIT
        )
        transfer = registry.open_transfer(dc_id=2, direction="download", total_size=None)
        permit = await transfer.acquire(MEDIA_SCHEDULER_UNIT)
        waiter = asyncio.create_task(transfer.acquire(MEDIA_SCHEDULER_UNIT))
        await asyncio.sleep(0)
        waiter.cancel()
        with pytest.raises(asyncio.CancelledError):
            await waiter
        permit.release()
        assert transfer.scheduler_snapshot.active_bytes == 0
        assert transfer.scheduler_snapshot.queued_bytes == 0

        await transfer.rebind(4)
        assert transfer.dc_id == 4
        rebound = await transfer.acquire(MEDIA_SCHEDULER_UNIT)
        rebound.release()
        await transfer.close()
        assert registry.scheduler_count == 0

    asyncio.run(run())


def test_scheduler_releases_a_grant_cancelled_before_the_waiter_resumes() -> None:
    async def run() -> None:
        registry = MediaSchedulerRegistry(
            download_max_bytes=MEDIA_SCHEDULER_UNIT, upload_max_bytes=MEDIA_SCHEDULER_UNIT
        )
        blocker = registry.open_transfer(dc_id=2, direction="download", total_size=1024)
        waiting = registry.open_transfer(dc_id=2, direction="download", total_size=1024)
        blocker_permit = await blocker.acquire(MEDIA_SCHEDULER_UNIT)
        waiter = asyncio.create_task(waiting.acquire(MEDIA_SCHEDULER_UNIT))
        await asyncio.sleep(0)
        asyncio.get_running_loop().call_soon(waiter.cancel)
        blocker_permit.release()
        with pytest.raises(asyncio.CancelledError):
            await waiter
        snapshot = waiting.scheduler_snapshot
        assert snapshot.active_bytes == 0
        assert snapshot.queued_bytes == 0
        await blocker.close()
        await waiting.close()
        assert registry.scheduler_count == 0

    asyncio.run(run())


def test_scheduler_cancellation_after_rebind_removes_the_destination_waiter() -> None:
    async def run() -> None:
        registry = MediaSchedulerRegistry(
            download_max_bytes=MEDIA_SCHEDULER_UNIT, upload_max_bytes=MEDIA_SCHEDULER_UNIT
        )
        transfer = registry.open_transfer(dc_id=2, direction="download", total_size=1024)
        destination_blocker = registry.open_transfer(dc_id=4, direction="download", total_size=1024)
        source_permit = await transfer.acquire(MEDIA_SCHEDULER_UNIT)
        destination_permit = await destination_blocker.acquire(MEDIA_SCHEDULER_UNIT)
        waiter = asyncio.create_task(transfer.acquire(MEDIA_SCHEDULER_UNIT))
        await asyncio.sleep(0)
        source_scheduler = cast(Any, transfer)._scheduler

        await transfer.rebind(4)
        destination_scheduler = cast(Any, transfer)._scheduler
        assert source_scheduler.snapshot().queued_bytes == 0
        assert destination_scheduler.snapshot().queued_bytes == MEDIA_SCHEDULER_UNIT

        waiter.cancel()
        with pytest.raises(asyncio.CancelledError):
            await waiter
        assert source_scheduler.snapshot().queued_bytes == 0
        assert destination_scheduler.snapshot().queued_bytes == 0

        source_permit.release()
        destination_permit.release()
        assert source_scheduler.snapshot().active_bytes == 0
        assert destination_scheduler.snapshot().active_bytes == 0
        await transfer.close()
        await destination_blocker.close()
        assert registry.scheduler_count == 0

    asyncio.run(run())


def test_scheduler_rejects_request_larger_than_configured_hard_cap() -> None:
    async def run() -> None:
        registry = MediaSchedulerRegistry(
            download_max_bytes=MEDIA_SCHEDULER_UNIT, upload_max_bytes=MEDIA_SCHEDULER_UNIT
        )
        transfer = registry.open_transfer(dc_id=2, direction="download", total_size=1024)
        with pytest.raises(ValueError, match="exceeds the per-DC byte limit"):
            await transfer.acquire(2 * MEDIA_SCHEDULER_UNIT)
        await transfer.close()

    asyncio.run(run())


@pytest.mark.parametrize(
    ("option", "value"),
    [
        ("media_download_max_in_flight_bytes_per_dc", MEDIA_SCHEDULER_UNIT - 1),
        ("media_upload_max_in_flight_bytes_per_dc", 0),
        ("media_download_small_queue_limit", 0),
        ("media_download_large_queue_limit", -1),
    ],
)
def test_client_config_rejects_invalid_scheduler_limits(option: str, value: int) -> None:
    with pytest.raises(ValueError, match=option):
        cast(Any, ClientConfig)(api_id=1, api_hash="hash", **{option: value})


UNIT = MEDIA_SCHEDULER_UNIT


def shared_registry(budget: MediaBudget, *, limit: int = 4 * UNIT) -> MediaSchedulerRegistry:
    return MediaSchedulerRegistry(
        download_max_bytes=limit, upload_max_bytes=limit, download_small_limit=1, download_large_limit=1, budget=budget
    )


@pytest.mark.parametrize("value", [0, UNIT - 1, True, float("nan"), 2.5 * UNIT])
def test_shared_media_budget_rejects_unusable_limits(value: Any) -> None:
    with pytest.raises(ValueError, match="max_bytes"):
        MediaBudget(value)


def test_shared_media_budget_bounds_rounded_uploads_and_downloads_across_registries() -> None:
    async def run() -> None:
        budget = MediaBudget(3 * UNIT + 1)
        first = shared_registry(budget)
        second = shared_registry(budget, limit=2 * UNIT)
        download = first.open_transfer(dc_id=2, direction="download", total_size=None)
        upload = second.open_transfer(dc_id=4, direction="upload", total_size=None)
        with pytest.raises(ValueError, match="shared byte limit"):
            await download.acquire(3 * UNIT + 1)
        with pytest.raises(ValueError, match="per-DC byte limit"):
            await upload.acquire(2 * UNIT + 1)
        with pytest.raises(ValueError, match="integer"):
            await upload.acquire(cast(Any, float("nan")))
        assert budget.max_bytes == 3 * UNIT + 1
        assert budget.queued_bytes == budget.active_bytes == 0

        held = await download.acquire(UNIT + 1)
        queued = asyncio.create_task(upload.acquire(2 * UNIT))
        await asyncio.sleep(0)
        assert budget.active_bytes == budget.queued_bytes == 2 * UNIT
        assert upload.scheduler_snapshot.active_transfers == upload.scheduler_snapshot.active_bytes == 0
        tail = await asyncio.wait_for(download.acquire(1), 1)
        assert budget.active_bytes == 3 * UNIT
        assert not queued.done()
        held.release()
        held.release()
        admitted = await asyncio.wait_for(queued, 1)
        assert budget.active_bytes == 3 * UNIT and budget.queued_bytes == 0
        assert upload.scheduler_snapshot.active_bytes == 2 * UNIT
        assert download.scheduler_snapshot.active_bytes == UNIT
        tail.release()
        admitted.release()
        assert budget.active_bytes == 0
        await first.close()
        await second.close()

    asyncio.run(run())


def test_shared_media_budget_keeps_local_transfer_caps_and_wakes_on_reconfiguration() -> None:
    async def run() -> None:
        budget = MediaBudget(6 * UNIT)
        registry = shared_registry(budget)
        first, second = [registry.open_transfer(dc_id=2, direction="download", total_size=1) for _ in range(2)]
        large = registry.open_transfer(dc_id=2, direction="download", total_size=None)
        other = registry.open_transfer(dc_id=4, direction="download", total_size=1)
        held = await first.acquire(UNIT)
        queued = asyncio.create_task(second.acquire(UNIT))
        await asyncio.sleep(0)
        assert budget.queued_bytes == UNIT
        large_permit = await asyncio.wait_for(large.acquire(2 * UNIT), 1)
        other_permit = await asyncio.wait_for(other.acquire(2 * UNIT), 1)
        assert budget.active_bytes == 5 * UNIT and not queued.done()
        registry.configure_download_limits(small_limit=2, large_limit=1)
        admitted = await asyncio.wait_for(queued, 1)
        assert budget.active_bytes == 6 * UNIT and budget.queued_bytes == 0
        assert first.scheduler_snapshot.active_transfers == 3
        for permit in (held, large_permit, other_permit, admitted):
            permit.release()
        await registry.close()
        assert registry.scheduler_count == budget.active_bytes == 0

    asyncio.run(run())


def test_shared_media_budget_cancels_only_the_closing_registry_and_retains_live_charges() -> None:
    async def run() -> None:
        budget = MediaBudget(2 * UNIT)
        first, second = shared_registry(budget), shared_registry(budget)
        owner = first.open_transfer(dc_id=2, direction="download", total_size=None)
        sibling = first.open_transfer(dc_id=4, direction="upload", total_size=1)
        survivor = second.open_transfer(dc_id=2, direction="download", total_size=None)
        held = await owner.acquire(2 * UNIT)
        cancelled = [asyncio.create_task(transfer.acquire(UNIT)) for transfer in (owner, sibling)]
        queued = asyncio.create_task(survivor.acquire(UNIT))
        await asyncio.sleep(0)
        assert budget.queued_bytes == 3 * UNIT
        await first.close()
        for task in cancelled:
            with pytest.raises(asyncio.CancelledError):
                await task
        assert budget.active_bytes == 2 * UNIT and budget.queued_bytes == UNIT
        assert not queued.done()
        with pytest.raises(RuntimeError, match="closed"):
            await owner.rebind(5)
        held.release()
        admitted = await asyncio.wait_for(queued, 1)
        assert budget.active_bytes == UNIT and budget.queued_bytes == 0
        admitted.release()
        await second.close()
        assert budget.active_bytes == 0

    asyncio.run(run())


def test_closing_registry_cancels_all_its_waiters_before_waking_other_clients() -> None:
    async def run() -> None:
        budget = MediaBudget(4 * UNIT)
        first = shared_registry(budget, limit=6 * UNIT)
        second = shared_registry(budget)
        holder = second.open_transfer(dc_id=2, direction="upload", total_size=None)
        large = first.open_transfer(dc_id=2, direction="download", total_size=None)
        sibling = first.open_transfer(dc_id=4, direction="upload", total_size=None)
        small = second.open_transfer(dc_id=4, direction="download", total_size=1)
        held = await holder.acquire(UNIT)
        blocked = asyncio.create_task(large.acquire(4 * UNIT))
        await asyncio.sleep(0)
        # Earn a full turn for the blocked head while another client holds one unit
        for _ in range(4):
            (await asyncio.wait_for(small.acquire(UNIT), 1)).release()
        cancelled = asyncio.create_task(sibling.acquire(UNIT))
        survivor = asyncio.create_task(small.acquire(UNIT))
        await asyncio.sleep(0)
        assert budget.queued_bytes == 6 * UNIT
        await first.close()
        for task in (blocked, cancelled):
            with pytest.raises(asyncio.CancelledError):
                await task
        (await asyncio.wait_for(survivor, 1)).release()
        assert budget.active_bytes == UNIT and budget.queued_bytes == 0
        held.release()
        await second.close()

    asyncio.run(run())


@pytest.mark.parametrize("shared", [False, True])
def test_registry_reopen_preserves_dc_limits_until_old_permits_drain(shared: bool) -> None:
    async def run() -> None:
        budget = MediaBudget(4 * UNIT) if shared else None
        registry = MediaSchedulerRegistry(download_max_bytes=2 * UNIT, upload_max_bytes=UNIT, download_small_limit=1, budget=budget)  # fmt: skip
        old = registry.open_transfer(dc_id=2, direction="download", total_size=1)
        held = await old.acquire(2 * UNIT)
        await registry.close()
        replacement = registry.open_transfer(dc_id=2, direction="download", total_size=1)
        waiting = asyncio.create_task(replacement.acquire(UNIT))
        await asyncio.sleep(0)
        assert not waiting.done()
        assert replacement.scheduler_snapshot.active_bytes == 2 * UNIT
        assert replacement.scheduler_snapshot.active_transfers == 1
        assert replacement.scheduler_snapshot.queued_bytes == UNIT
        held.release()
        (await asyncio.wait_for(waiting, 1)).release()
        await registry.close()
        assert registry.scheduler_count == 0

    asyncio.run(run())


def test_shared_media_budget_keeps_fifo_and_charge_across_rebind_and_cancellation() -> None:
    async def run() -> None:
        budget = MediaBudget(2 * UNIT)
        registry = shared_registry(budget)
        competing = shared_registry(budget)
        transfer = registry.open_transfer(dc_id=2, direction="download", total_size=None)
        other = competing.open_transfer(dc_id=2, direction="upload", total_size=None)
        held = await transfer.acquire(2 * UNIT)
        head, middle, tail = [asyncio.create_task(transfer.acquire(charge)) for charge in (2 * UNIT, UNIT, UNIT)]
        await asyncio.sleep(0)
        await transfer.rebind(4)
        assert budget.active_bytes == 2 * UNIT and budget.queued_bytes == 4 * UNIT
        assert transfer.scheduler_snapshot.active_bytes == 0
        middle.cancel()
        head.cancel()
        with pytest.raises(asyncio.CancelledError):
            await middle
        with pytest.raises(asyncio.CancelledError):
            await head
        assert budget.queued_bytes == transfer.scheduler_snapshot.queued_bytes == UNIT
        waiting = asyncio.create_task(other.acquire(2 * UNIT))
        await asyncio.sleep(0)
        held.release()
        assert budget.active_bytes == UNIT and budget.queued_bytes == 2 * UNIT
        assert registry.scheduler_count == 1
        tail.cancel()
        with pytest.raises(asyncio.CancelledError):
            await tail
        permit = await asyncio.wait_for(waiting, 1)
        assert budget.active_bytes == 2 * UNIT and budget.queued_bytes == 0
        assert transfer.scheduler_snapshot.active_bytes == 0
        permit.release()
        await transfer.close()
        await other.close()
        assert registry.scheduler_count == competing.scheduler_count == budget.active_bytes == 0

    asyncio.run(run())


def test_shared_media_budget_preempts_background_and_limits_foreground_bursts() -> None:
    async def run() -> None:
        budget = MediaBudget(UNIT)
        first, second = shared_registry(budget), shared_registry(budget)
        background = first.open_transfer(dc_id=2, direction="download", total_size=None, priority="background")
        foreground = second.open_transfer(dc_id=4, direction="upload", total_size=1)
        held = await background.acquire(UNIT)
        waiting = asyncio.create_task(background.acquire(UNIT))
        burst = [asyncio.create_task(foreground.acquire(UNIT)) for _ in range(9)]
        await asyncio.sleep(0)
        held.release()
        for task in burst[:8]:
            permit = await asyncio.wait_for(task, 1)
            assert not waiting.done()
            permit.release()
        background_permit = await asyncio.wait_for(waiting, 1)
        assert not burst[-1].done()
        background_permit.release()
        (await asyncio.wait_for(burst[-1], 1)).release()
        assert budget.active_bytes == budget.queued_bytes == 0
        await first.close()
        await second.close()

    asyncio.run(run())


@pytest.mark.parametrize("local_cap", [False, True])
def test_shared_media_budget_small_requests_fill_gaps_without_starving_large_ones(local_cap: bool) -> None:
    async def run() -> None:
        budget = MediaBudget((6 if local_cap else 4) * UNIT)
        registry = shared_registry(budget, limit=(4 if local_cap else 6) * UNIT)
        other = shared_registry(budget)
        large = registry.open_transfer(dc_id=2, direction="download", total_size=None)
        small = (registry if local_cap else other).open_transfer(dc_id=2, direction="download", total_size=1)
        held = await large.acquire(UNIT)
        waiting = asyncio.create_task(large.acquire(4 * UNIT))
        await asyncio.sleep(0)
        for _ in range(4):
            (await asyncio.wait_for(small.acquire(UNIT), 1)).release()
        later = asyncio.create_task(small.acquire(UNIT))
        await asyncio.sleep(0)
        assert not waiting.done() and not later.done()
        if local_cap:
            # A local capacity shortage must leave other DCs free to use the aggregate headroom
            independent = other.open_transfer(dc_id=4, direction="upload", total_size=None)
            (await asyncio.wait_for(independent.acquire(2 * UNIT), 1)).release()
        held.release()
        next_large = await asyncio.wait_for(waiting, 1)
        assert not later.done()
        next_large.release()
        (await asyncio.wait_for(later, 1)).release()
        await registry.close()
        await other.close()
        assert budget.active_bytes == budget.queued_bytes == 0

    asyncio.run(run())


def test_shared_media_budget_rejects_a_second_event_loop_until_drained() -> None:
    budget = MediaBudget(2 * UNIT)
    first, second = shared_registry(budget), shared_registry(budget)
    owner = first.open_transfer(dc_id=2, direction="upload", total_size=None)
    other = second.open_transfer(dc_id=2, direction="download", total_size=None)
    with asyncio.Runner() as loop_a, asyncio.Runner() as loop_b:
        permit = loop_a.run(owner.acquire(UNIT))
        with pytest.raises(RuntimeError, match="same event loop"):
            loop_b.run(other.acquire(UNIT))
        with pytest.raises(RuntimeError, match="same event loop"):
            loop_b.run(permit.__aexit__(None, None, None))
        assert budget.active_bytes == UNIT and not permit.released
        loop_a.run(permit.__aexit__(None, None, None))
        loop_a.run(first.close())
        admitted = loop_b.run(other.acquire(UNIT))
        loop_b.run(admitted.__aexit__(None, None, None))
        loop_b.run(second.close())
    assert budget.active_bytes == budget.queued_bytes == 0


class Sender:
    is_connected = True
    connection_initialized = True

    def __init__(self, respond: Callable[[Any], object] | None = None) -> None:
        self.respond = respond
        self.calls: asyncio.Queue[tuple[Any, asyncio.Future[object]]] = asyncio.Queue()

    async def request(self, request: object, **kwargs: object) -> object:
        del kwargs
        if self.respond is not None:
            return self.respond(request)
        result = asyncio.get_running_loop().create_future()
        self.calls.put_nowait((request, result))
        return await result


def make_client(*, budget: int = 2 * UNIT, small_limit: int = 5, large_limit: int = 2, home_dc: int = 2) -> Client:
    client = Client(
        ClientConfig(
            api_id=1,
            api_hash="synthetic",
            dc_id=home_dc,
            session_storage=InMemorySessionStorage(),
            media_download_max_in_flight_bytes_per_dc=budget,
            media_download_small_queue_limit=small_limit,
            media_download_large_queue_limit=large_limit,
            media_idle_close=None,
        )
    )
    client._connected = True
    return client


def cdn_request(offset: int = 0, *, limit: int = UNIT) -> object:
    return functions.UploadGetCdnFile(file_token=b"synthetic", offset=offset, limit=limit)


def watch_cdn_acquires(monkeypatch: pytest.MonkeyPatch) -> asyncio.Queue[int]:
    attempts: asyncio.Queue[int] = asyncio.Queue()
    acquire = MediaTransfer.acquire

    async def observed(transfer: MediaTransfer, requested_bytes: int, **kwargs: Any) -> Any:
        if transfer.dc_id == 4:
            attempts.put_nowait(requested_bytes)
        return await acquire(transfer, requested_bytes, **kwargs)

    monkeypatch.setattr(MediaTransfer, "acquire", observed)
    return attempts


def snapshot(client: Client, dc_id: int = 4) -> Any:
    return client._media_schedulers._schedulers[(dc_id, "download")].snapshot()


def test_redirected_downloads_charge_complete_wire_ranges_and_separate_dcs(monkeypatch: pytest.MonkeyPatch) -> None:
    async def scenario() -> None:
        attempts = watch_cdn_acquires(monkeypatch)
        client = make_client()
        plaintext = bytes(range(256)) * 512
        key, iv = bytes(range(32)), bytes(range(12)) + b"\0" * 4
        ciphertext = media_ctr_crypt(plaintext, key, iv)
        redirect = types.UploadFileCdnRedirect(
            dc_id=4,
            file_token=b"synthetic",
            encryption_key=key,
            encryption_iv=iv,
            file_hashes=(types.FileHash(offset=0, limit=len(plaintext), hash=hashlib.sha256(plaintext).digest()),),
        )
        client._sender = cast(Any, Sender(lambda request: redirect))
        cdn, other_cdn = Sender(), Sender()
        client._cdn_senders = {4: cast(Any, cdn), 5: cast(Any, other_cdn)}
        location = types.InputDocumentFileLocation(id=1, access_hash=2, file_reference=b"synthetic", thumb_size="")
        async with AsyncExitStack() as stack:
            contexts = [
                await stack.enter_async_context(_MediaInvokeContext(client, 0, kind="download", dc_id=2, total_size=len(plaintext)))
                for _ in range(3)
            ]  # fmt: skip

            async def fetch(context: _MediaInvokeContext) -> bytes | None:
                result = await download_file(context, location, offset=1024, limit=1024, part_size=1024)
                return result.data

            first = asyncio.create_task(fetch(contexts[0]))
            request, first_reply = await asyncio.wait_for(cdn.calls.get(), 2)
            assert (request.offset, request.limit) == (0, 2 * UNIT)
            assert await attempts.get() == 2 * UNIT
            second = asyncio.create_task(fetch(contexts[1]))
            assert await asyncio.wait_for(attempts.get(), 2) == 2 * UNIT
            assert cdn.calls.empty()
            assert snapshot(client).active_bytes == 2 * UNIT
            assert snapshot(client).queued_bytes == 2 * UNIT
            assert snapshot(client, 2).active_bytes == 0
            separate = asyncio.create_task(contexts[2].invoke_cdn(cdn_request(limit=2 * UNIT), dc_id=5))
            _, separate_reply = await asyncio.wait_for(other_cdn.calls.get(), 2)
            assert snapshot(client, 5).active_bytes == 2 * UNIT
            separate_reply.set_result(types.UploadCdnFile(bytes=b"other DC"))
            await separate
            first_reply.set_result(types.UploadCdnFile(bytes=ciphertext))
            assert await first == plaintext[1024:2048]
            _, second_reply = await asyncio.wait_for(cdn.calls.get(), 2)
            second_reply.set_result(types.UploadCdnFile(bytes=ciphertext))
            assert await second == plaintext[1024:2048]
            assert snapshot(client).active_bytes == 0
        assert client._media_schedulers.scheduler_count == 0

    asyncio.run(scenario())


@pytest.mark.parametrize("total_size", [1024, None, 20 * 1024 * 1024])
def test_cdn_operation_limits_count_transfers_and_preserve_size_class(monkeypatch: pytest.MonkeyPatch, total_size: int | None) -> None:  # fmt: skip
    async def scenario() -> None:
        attempts = watch_cdn_acquires(monkeypatch)
        client = make_client(budget=6 * UNIT, small_limit=1, large_limit=1)
        sender = Sender()
        client._cdn_senders[4] = cast(Any, sender)
        other_size = None if total_size == 1024 else 1024
        async with AsyncExitStack() as stack:
            first, competing, other_class = [
                await stack.enter_async_context(_MediaInvokeContext(client, 0, kind="download", dc_id=2, total_size=size))
                for size in (total_size, total_size, other_size)
            ]  # fmt: skip
            tasks = [asyncio.create_task(first.invoke_cdn(cdn_request(offset), dc_id=4)) for offset in (0, 4096)]
            replies = [(await asyncio.wait_for(sender.calls.get(), 2))[1] for _ in tasks]
            assert [await attempts.get() for _ in tasks] == [UNIT, UNIT]
            waiting = asyncio.create_task(competing.invoke_cdn(cdn_request(8192), dc_id=4))
            await asyncio.wait_for(attempts.get(), 2)
            assert sender.calls.empty()
            assert snapshot(client).active_transfers == 1
            assert snapshot(client).active_bytes == 2 * UNIT
            independent = asyncio.create_task(other_class.invoke_cdn(cdn_request(12288), dc_id=4))
            _, independent_reply = await asyncio.wait_for(sender.calls.get(), 2)
            assert snapshot(client).active_transfers == 2
            replies[0].set_result(types.UploadCdnFile(bytes=b"first part"))
            await tasks[0]
            assert sender.calls.empty()
            replies[1].set_result(types.UploadCdnFile(bytes=b"second part"))
            await tasks[1]
            request, waiting_reply = await asyncio.wait_for(sender.calls.get(), 2)
            assert request.offset == 8192
            waiting_reply.set_result(types.UploadCdnFile(bytes=b"next transfer"))
            independent_reply.set_result(types.UploadCdnFile(bytes=b"other size"))
            await asyncio.gather(waiting, independent)
        assert client._media_schedulers.scheduler_count == 0

    asyncio.run(scenario())


@pytest.mark.parametrize("outcome", ["cancel", "rpc_error", "decode_error"])
def test_cdn_live_permits_release_on_cancellation_and_errors(outcome: str) -> None:
    async def scenario() -> None:
        client = make_client(budget=UNIT)
        sender = Sender()
        client._cdn_senders[4] = cast(Any, sender)
        async with _MediaInvokeContext(client, 0, kind="download", dc_id=2) as context:
            task = asyncio.create_task(context.invoke_cdn(cdn_request(), dc_id=4, retry=False))
            _, reply = await asyncio.wait_for(sender.calls.get(), 2)
            assert snapshot(client).active_bytes == UNIT
            if outcome == "cancel":
                task.cancel()
                expected = asyncio.CancelledError
            elif outcome == "rpc_error":
                reply.set_result(types.Error(code=400, text="SYNTHETIC_FAILURE"))
                expected = BadRequest
            else:
                reply.set_result(b"bad")
                expected = ValueError
            with pytest.raises(expected):
                await task
            assert snapshot(client).active_bytes == 0
            assert snapshot(client).active_transfers == 0
            next_task = asyncio.create_task(context.invoke_cdn(cdn_request(), dc_id=4))
            _, next_reply = await asyncio.wait_for(sender.calls.get(), 2)
            next_reply.set_result(types.UploadCdnFile(bytes=b"capacity reused"))
            await next_task
        assert client._media_schedulers.scheduler_count == 0
        with pytest.raises(RuntimeError, match="closed"):
            await context.invoke_cdn(cdn_request(), dc_id=4)

    asyncio.run(scenario())


@pytest.mark.parametrize("close_context", [False, True])
def test_cdn_queued_requests_cancel_without_dispatch_or_retained_capacity(monkeypatch: pytest.MonkeyPatch, close_context: bool) -> None:  # fmt: skip
    async def scenario() -> None:
        attempts = watch_cdn_acquires(monkeypatch)
        client = make_client(budget=UNIT)
        sender = Sender()
        client._cdn_senders[4] = cast(Any, sender)
        async with (
            _MediaInvokeContext(client, 0, kind="download", dc_id=2) as active,
            _MediaInvokeContext(client, 0, kind="download", dc_id=2) as queued,
        ):
            first = asyncio.create_task(active.invoke_cdn(cdn_request(), dc_id=4))
            _, reply = await asyncio.wait_for(sender.calls.get(), 2)
            await attempts.get()
            waiting = asyncio.create_task(queued.invoke_cdn(cdn_request(), dc_id=4))
            await asyncio.wait_for(attempts.get(), 2)
            assert snapshot(client).queued_bytes == UNIT
            if close_context:
                await queued.__aexit__(None, None, None)
            else:
                waiting.cancel()
            with pytest.raises(asyncio.CancelledError):
                await waiting
            assert snapshot(client).queued_bytes == 0
            assert sender.calls.empty()
            assert snapshot(client).active_bytes == UNIT
            reply.set_result(types.UploadCdnFile(bytes=b"active request"))
            await first
        assert client._media_schedulers.scheduler_count == 0

    asyncio.run(scenario())


@pytest.mark.parametrize("event", ["flood", "logout"])
def test_queued_media_rechecks_login_and_method_wait_before_sending(
    monkeypatch: pytest.MonkeyPatch, event: str
) -> None:
    async def scenario() -> None:
        client = make_client(budget=UNIT)
        sender = Sender()
        client._cdn_senders[4] = cast(Any, sender)
        competing = client._media_schedulers.open_transfer(dc_id=4, direction="download", total_size=1024)
        async with _MediaInvokeContext(client, 0, kind="download", dc_id=2) as context:
            permit = await competing.acquire(UNIT)
            attempts = watch_cdn_acquires(monkeypatch)
            task = asyncio.create_task(context.invoke_cdn(cdn_request(), dc_id=4, flood_sleep_threshold=0))
            await asyncio.wait_for(attempts.get(), 2)
            assert snapshot(client).queued_bytes == UNIT
            if event == "flood":
                assert client._method_flood_wait_cache.remember(
                    cdn_request(4096), FloodWait(10, message="FLOOD_WAIT_10")
                )
            else:
                client._session_generation += 1
            permit.release()
            with pytest.raises(FloodWait if event == "flood" else ClientDisconnected):
                await asyncio.wait_for(task, 2)
            assert sender.calls.empty()
            assert snapshot(client).active_bytes == snapshot(client).queued_bytes == 0
        await competing.close()
        assert client._media_schedulers.scheduler_count == 0

    asyncio.run(scenario())


def test_cdn_flood_sleep_releases_capacity_and_retry_reacquires(monkeypatch: pytest.MonkeyPatch) -> None:
    async def scenario() -> None:
        attempts = watch_cdn_acquires(monkeypatch)
        client = make_client(budget=UNIT)
        now = [0.0]
        client._method_flood_wait_cache = MethodFloodWaitCache(8, clock=lambda: now[0])
        sleeping, wake = asyncio.Event(), asyncio.Event()

        async def sleep(seconds: float) -> None:
            assert seconds == 1
            assert snapshot(client).active_bytes == 0
            sleeping.set()
            await wake.wait()
            now[0] += seconds

        monkeypatch.setattr(client_module.asyncio, "sleep", sleep)
        sender = Sender()
        client._cdn_senders[4] = cast(Any, sender)
        async with _MediaInvokeContext(client, 0, kind="download", dc_id=2) as context:
            task = asyncio.create_task(context.invoke_cdn(cdn_request(), dc_id=4, flood_sleep_threshold=1))
            _, first_reply = await asyncio.wait_for(sender.calls.get(), 2)
            await attempts.get()
            first_reply.set_result(types.Error(code=420, text="FLOOD_WAIT_1"))
            await asyncio.wait_for(sleeping.wait(), 2)
            competing = client._media_schedulers.open_transfer(dc_id=4, direction="download", total_size=1024)
            permit = await asyncio.wait_for(competing.acquire(UNIT), 2)
            await attempts.get()
            wake.set()
            await asyncio.wait_for(attempts.get(), 2)
            assert sender.calls.empty()
            assert snapshot(client).queued_bytes == UNIT
            permit.release()
            _, second_reply = await asyncio.wait_for(sender.calls.get(), 2)
            assert snapshot(client).active_bytes == UNIT
            second_reply.set_result(types.UploadCdnFile(bytes=b"retry"))
            await task
            await competing.close()
        assert client._media_schedulers.scheduler_count == 0

    asyncio.run(scenario())


def test_cdn_inherits_registered_transfer_priority(monkeypatch: pytest.MonkeyPatch) -> None:
    async def scenario() -> None:
        attempts = watch_cdn_acquires(monkeypatch)
        client = make_client(budget=UNIT)
        sender = Sender()
        client._cdn_senders[4] = cast(Any, sender)
        blocker = client._media_schedulers.open_transfer(dc_id=4, direction="download", total_size=1024)
        permit = await blocker.acquire(UNIT)
        await attempts.get()
        async with AsyncExitStack() as stack:
            background = await stack.enter_async_context(_MediaInvokeContext(client, 0, kind="download", dc_id=2, defer_transfer=True))  # fmt: skip
            foreground = await stack.enter_async_context(_MediaInvokeContext(client, 0, kind="download", dc_id=2, total_size=1024))  # fmt: skip
            await background.register_transfer(1024, priority="background")
            background_task = asyncio.create_task(background.invoke_cdn(cdn_request(4096), dc_id=4))
            await asyncio.wait_for(attempts.get(), 2)
            foreground_task = asyncio.create_task(foreground.invoke_cdn(cdn_request(8192), dc_id=4))
            await asyncio.wait_for(attempts.get(), 2)
            assert snapshot(client).queued_bytes == 2 * UNIT
            permit.release()
            request, reply = await asyncio.wait_for(sender.calls.get(), 2)
            assert request.offset == 8192
            reply.set_result(types.UploadCdnFile(bytes=b"foreground"))
            await foreground_task
            request, reply = await asyncio.wait_for(sender.calls.get(), 2)
            assert request.offset == 4096
            reply.set_result(types.UploadCdnFile(bytes=b"background"))
            await background_task
            await blocker.close()
        assert client._media_schedulers.scheduler_count == 0

    asyncio.run(scenario())


def test_cdn_hash_and_reupload_requests_keep_origin_route_with_same_dc_budget() -> None:
    async def scenario() -> None:
        client = make_client(budget=UNIT, home_dc=4)
        plaintext = b"synthetic CDN file"
        key, iv = bytes(range(32)), bytes(range(12)) + b"\0" * 4
        file_hash = types.FileHash(offset=0, limit=len(plaintext), hash=hashlib.sha256(plaintext).digest())
        origin_requests: list[str] = []
        cdn_requests: list[str] = []

        def origin(request: Any) -> object:
            origin_requests.append(type(request).QUALNAME)
            assert snapshot(client).active_bytes == UNIT
            assert snapshot(client).active_transfers == 1
            if isinstance(request, functions.UploadGetFile):
                return types.UploadFileCdnRedirect(dc_id=4, file_token=b"synthetic", encryption_key=key, encryption_iv=iv, file_hashes=())  # fmt: skip
            assert isinstance(request, functions.UploadGetCdnFileHashes | functions.UploadReuploadCdnFile)
            return (file_hash,)

        def cdn(request: Any) -> object:
            cdn_requests.append(type(request).QUALNAME)
            assert isinstance(request, functions.UploadGetCdnFile)
            assert snapshot(client).active_bytes == UNIT
            assert snapshot(client).active_transfers == 1
            if len(cdn_requests) == 1:
                return types.UploadCdnFileReuploadNeeded(request_token=b"synthetic reupload")
            return types.UploadCdnFile(bytes=media_ctr_crypt(plaintext, key, iv))

        client._sender = cast(Any, Sender(origin))
        client._cdn_senders[4] = cast(Any, Sender(cdn))
        async with _MediaInvokeContext(client, 0, kind="download", dc_id=4, total_size=len(plaintext)) as context:
            location = types.InputDocumentFileLocation(id=1, access_hash=2, file_reference=b"synthetic", thumb_size="")
            result = await asyncio.wait_for(
                download_file(context, location, part_size=1024, total_size=len(plaintext)), 2
            )
            assert result.data == plaintext
            assert origin_requests == ["upload.getFile", "upload.getCdnFileHashes", "upload.reuploadCdnFile"]
            assert cdn_requests == ["upload.getCdnFile", "upload.getCdnFile"]
        assert client._media_schedulers.scheduler_count == 0

    asyncio.run(scenario())


def test_overlapping_read_ahead_leaves_operation_capacity_for_foreground(monkeypatch: pytest.MonkeyPatch) -> None:
    async def scenario() -> None:
        client = make_client(budget=3 * UNIT, large_limit=2)
        started = asyncio.Queue()
        release = asyncio.Event()

        async def invoke(request: object, **_kwargs: object) -> object:
            started.put_nowait(request)
            await release.wait()
            return True

        monkeypatch.setattr(client, "invoke", invoke)
        ctx = client_module._MediaInvokeContext(client, 0, kind="download", dc_id=2)
        async with ctx:
            requests = [asyncio.create_task(ctx(i, _media_priority="background")) for i in (1, 2)]
            try:
                assert {await asyncio.wait_for(started.get(), 2), await asyncio.wait_for(started.get(), 2)} == {1, 2}
                requests.append(asyncio.create_task(ctx(3)))
                assert await asyncio.wait_for(started.get(), 2) == 3
            finally:
                release.set()
                await asyncio.gather(*requests)
        assert client._media_schedulers.scheduler_count == 0

    asyncio.run(scenario())


def test_scheduler_preserves_partial_deficit_credit_across_different_charges() -> None:
    async def run() -> None:
        registry = MediaSchedulerRegistry(download_max_bytes=4 * UNIT, upload_max_bytes=UNIT, download_small_limit=1)
        blocker, first, second, third = [registry.open_transfer(dc_id=2, direction="download", total_size=1024) for _ in range(4)]  # fmt: skip
        occupied = await blocker.acquire(4 * UNIT)
        first_waiter = asyncio.create_task(first.acquire(4 * UNIT))
        second_waiter = asyncio.create_task(second.acquire(2 * UNIT))
        third_waiter = asyncio.create_task(third.acquire(4 * UNIT))
        await asyncio.sleep(0)
        occupied.release()

        # The second transfer wins on round two. First has earned two credits and third only one
        granted = await asyncio.wait_for(second_waiter, 1)
        assert not first_waiter.done() and not third_waiter.done()
        assert second.scheduler_snapshot.active_transfers == 1
        await second.close()
        assert second.scheduler_snapshot.active_transfers == 1
        granted.release()
        granted = await asyncio.wait_for(first_waiter, 1)
        assert not third_waiter.done()
        granted.release()
        (await asyncio.wait_for(third_waiter, 1)).release()
        assert first.scheduler_snapshot.active_transfers == first.scheduler_snapshot.queued_transfers == 0
        await registry.close()
        assert registry.scheduler_count == 0

    asyncio.run(run())


def test_scheduler_skips_cancelled_fifo_head_before_its_owner_resumes() -> None:
    async def run() -> None:
        registry = MediaSchedulerRegistry(download_max_bytes=UNIT, upload_max_bytes=UNIT)
        transfer = registry.open_transfer(dc_id=2, direction="upload", total_size=1024)
        occupied = await transfer.acquire(UNIT)
        cancelled = asyncio.create_task(transfer.acquire(UNIT))
        ready = asyncio.create_task(transfer.acquire(UNIT))
        await asyncio.sleep(0)
        cancelled.cancel()
        occupied.release()
        with pytest.raises(asyncio.CancelledError):
            await cancelled
        permit = await asyncio.wait_for(ready, 1)
        assert transfer.scheduler_snapshot.queued_bytes == 0
        assert transfer.scheduler_snapshot.active_bytes == UNIT
        assert transfer.scheduler_snapshot.grants == 2
        permit.release()
        await transfer.close()
        assert registry.scheduler_count == 0

    asyncio.run(run())


def test_scheduler_rejects_invalid_per_request_priority_without_charging() -> None:
    async def run() -> None:
        registry = MediaSchedulerRegistry(download_max_bytes=UNIT, upload_max_bytes=UNIT)
        transfer = registry.open_transfer(dc_id=2, direction="upload", total_size=None)
        with pytest.raises(ValueError, match="priority"):
            await transfer.acquire(UNIT, priority=cast(Any, "urgent"))
        assert transfer.scheduler_snapshot.active_bytes == transfer.scheduler_snapshot.queued_bytes == 0
        await transfer.close()
        assert registry.scheduler_count == 0

    asyncio.run(run())
