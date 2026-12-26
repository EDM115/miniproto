"""Per-datacenter media sender pools and scheduled request routing."""

from __future__ import annotations

import asyncio
import time
from collections.abc import Callable
from typing import TYPE_CHECKING, Any, Literal, cast

from miniproto.connection.sender import MTProtoSender, QuickAckReceipt
from miniproto.errors import DatacenterMigration
from miniproto.invoke import RawSender, _sender_fatal_pending
from miniproto.media.scheduler import MEDIA_SCHEDULER_UNIT, MediaPriority, MediaTransfer
from miniproto.observability import record_metric
from miniproto.raw import functions

if TYPE_CHECKING:
    from miniproto.client import Client
    from miniproto.media.download import DownloadRangeCache


class _MediaRouteChanged(Exception):
    """Signal a queued request whose transfer moved to another DC before writing"""


class _MediaInvokeContext:
    """Async callable that routes media RPCs through a scheduled per-DC lane pool.

    Args:
        client: Owning high-level client that provides sender pools and scheduler registry.
        lane_count: Maximum lanes requested from a shared pool. Zero uses the main sender for local requests.
        kind: Transfer direction registered with the scheduler.
        dc_id: Optional fixed media datacenter; omitted values resolve from current session state.
        total_size: Optional total transfer bytes supplied to scheduler accounting.
        priority: Default foreground or background scheduler priority.
        defer_transfer: Whether opening the context should postpone transfer registration until requested.
    """

    def __init__(
        self,
        client: Client,
        lane_count: int,
        *,
        kind: Literal["download", "upload"],
        dc_id: int | None = None,
        total_size: int | None = None,
        priority: MediaPriority = "foreground",
        defer_transfer: bool = False,
    ) -> None:
        """Bind a client, transfer direction, lane count, optional target DC and scheduler policy.

        Args:
            client: Owning client used for sender pools, current DC lookup and scheduling.
            lane_count: Requested number of media lanes, with zero disabling pool use.
            kind: Download or upload transfer direction.
            dc_id: Optional media datacenter override.
            total_size: Optional byte total for the persistent scheduler transfer.
            priority: Default scheduler priority for non-overridden requests.
            defer_transfer: Whether to wait for ``register_transfer`` rather than registering on entry.
        """
        self._client = client
        self._generation = client._session_generation
        self._lane_count = lane_count
        self._kind = kind
        self._dc_id = dc_id
        self._total_size = total_size
        self._priority = priority
        self._defer_transfer = defer_transfer
        self._pool: _MediaSenderPool | None = None
        self._transfer: MediaTransfer | None = None
        self._background_transfer: MediaTransfer | None = None
        self._background_users = 0
        self._cdn_transfers: dict[int, MediaTransfer] = {}
        self._target_dc: int | None = None
        self._closed = False

    async def __aenter__(self) -> _MediaInvokeContext:
        """Select a pool, leaving connections unopened until a part actually needs them."""
        if not self._client.is_connected:
            raise ConnectionError("client must be connected before starting media requests")
        primary = await self._client._current_dc_id()
        self._check_login()
        self._target_dc = self._dc_id if self._dc_id is not None else primary
        if self._lane_count > 0 or self._target_dc != primary:
            self._pool = await self._client._transfer_pool(
                kind=self._kind, lane_count=max(1, self._lane_count), dc_id=self._target_dc
            )
        if not self._defer_transfer:
            await self.register_transfer(self._total_size)
        return self

    def _check_login(self) -> None:
        """Keep older transfers and delayed prefetch work from using a replacement login."""
        if self._generation != self._client._session_generation or not self._client.is_connected:
            raise ConnectionError("media transfer belongs to an inactive login")

    def range_cache(self, max_bytes: int) -> DownloadRangeCache:
        """Select the implicit cache for one client and connected login.

        Args:
            max_bytes: Validated byte limit for completed payloads shared by this login.
        """
        from miniproto.media.download import DownloadRangeCache

        self._check_login()
        cache = self._client._range_cache
        if cache is None:
            cache = self._client._range_cache = DownloadRangeCache(max_bytes=max_bytes)
        elif cache.max_bytes != max_bytes:
            cache._resize(max_bytes)
        return cache

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, tb: object | None
    ) -> None:
        """Close the owned scheduler transfers when leaving the async context.

        Args:
            exc_type: Exception class that left the context, if any.
            exc: Exception instance that left the context, if any.
            tb: Context-manager traceback object, if any.
        """
        del exc_type, exc, tb
        self._closed = True
        transfer = self._transfer
        self._transfer = None
        if transfer is not None:
            await transfer.close()
        cdn_transfers = tuple(self._cdn_transfers.values())
        self._cdn_transfers.clear()
        for cdn_transfer in cdn_transfers:
            await cdn_transfer.close()

    async def register_transfer(
        self, total_size: int | None, *, priority: MediaPriority | None = None
    ) -> MediaTransfer:
        """Return the context transfer, opening it lazily with the selected priority.

        Raises:
            RuntimeError: If the context has already exited.

        Args:
            total_size: Optional byte total recorded for a newly opened scheduler transfer.
            priority: Optional per-transfer priority overriding the context default.
        """
        if self._closed:
            raise RuntimeError("media invoke context is closed")
        if self._transfer is not None:
            return self._transfer
        target_dc = self._target_dc
        if target_dc is None:
            target_dc = self._dc_id if self._dc_id is not None else await self._client._current_dc_id()
            self._target_dc = target_dc
        self._transfer = self._client._media_schedulers.open_transfer(
            dc_id=target_dc,
            direction=self._kind,
            total_size=total_size,
            priority=self._priority if priority is None else priority,
        )
        return self._transfer

    async def __call__(self, raw_request: object, **kwargs: Any) -> object:
        """Schedule, dispatch and release one media RPC, rerouting FILE migrations to another DC.

        Overlapping prefetch requests share one background registration until the last one finishes.

        Args:
            raw_request: Generated media TL request whose payload or limit determines scheduler weight.
            **kwargs: Invocation options forwarded to the main client or selected media lane; ``_media_priority`` is consumed locally.

        Raises:
            ValueError: If ``_media_priority`` is not ``"foreground"`` or ``"background"``.
        """
        request_priority = cast(MediaPriority, kwargs.pop("_media_priority", self._priority))
        self._check_login()
        if request_priority not in {"foreground", "background"}:
            raise ValueError("_media_priority must be foreground or background")
        background = request_priority == "background"
        if background:
            dc_id = self._target_dc or await self._client._current_dc_id()
            if self._background_transfer is None:
                self._background_transfer = self._client._media_schedulers.open_transfer(
                    dc_id=dc_id, direction=self._kind, total_size=self._total_size, priority="background"
                )
            transfer = self._background_transfer
            self._background_users += 1
        else:
            transfer = self._transfer or await self.register_transfer(self._total_size)
        try:
            redirected_dcs: set[int] = set()
            while True:
                if self._target_dc is not None and transfer.dc_id != self._target_dc:
                    await transfer.rebind(self._target_dc)
                self._check_login()
                pool = self._pool
                try:
                    if pool is None:
                        return await self._client._invoke_media_origin(raw_request, transfer, **kwargs)
                    return await pool.invoke(raw_request, media_transfer=transfer, **kwargs)
                except _MediaRouteChanged:
                    continue
                except DatacenterMigration as exc:
                    if (
                        exc.kind != "FILE"
                        or (pool is not None and pool._dc_id == exc.dc_id)
                        or exc.dc_id in redirected_dcs
                        or len(redirected_dcs) >= max(1, self._client.config.max_request_retries)
                    ):
                        raise
                    target_dc = exc.dc_id
                redirected_dcs.add(target_dc)
                if self._target_dc == target_dc:
                    continue
                record_metric(
                    "client.media_file_migrations", 1, attributes={"kind": self._kind, "target_dc_id": target_dc}
                )
                target_pool = await self._client._transfer_pool(
                    kind=self._kind, lane_count=max(1, self._lane_count), dc_id=target_dc
                )
                self._target_dc = target_dc
                self._pool = target_pool
                for registered in (self._transfer, self._background_transfer):
                    if registered is not None:
                        await registered.rebind(target_dc)
        finally:
            if background:
                self._background_users -= 1
                if not self._background_users:
                    self._background_transfer = None
                    await transfer.close()

    async def invoke_cdn(self, raw_request: object, *, dc_id: int, **kwargs: Any) -> object:
        """Invoke a CDN retrieval RPC through an independently authenticated CDN sender.

        Args:
            raw_request: CDN-only request, normally ``upload.getCdnFile``.
            dc_id: CDN datacenter carried by the file redirect.
            **kwargs: Request timeout, flood-wait and retry options forwarded to the sender lifecycle.
        """
        if self._closed:
            raise RuntimeError("media invoke context is closed")
        self._check_login()
        if not isinstance(raw_request, functions.UploadGetCdnFile):
            raise ValueError("only upload.getCdnFile can be sent to a CDN data center")
        transfer = self._cdn_transfers.get(dc_id)
        if transfer is None:
            origin_transfer = self._transfer or await self.register_transfer(self._total_size)
            transfer = self._client._media_schedulers.open_transfer(
                dc_id=dc_id,
                direction="download",
                total_size=origin_transfer.total_size,
                priority=origin_transfer.priority,
            )
            self._cdn_transfers[dc_id] = transfer

        async def ensure_sender() -> RawSender:
            """Return the current cached sender for the redirected CDN datacenter."""
            return await self._client._get_cdn_sender(dc_id)

        async def drop_sender(expected: RawSender) -> None:
            """Drop only the failed CDN sender instance.

            Args:
                expected: Failed CDN sender that must not evict a newer replacement.
            """
            await self._client._drop_cdn_sender(dc_id, expected)

        return await self._client._invoke_via_sender(
            raw_request,
            ensure_sender=ensure_sender,
            drop_sender=drop_sender,
            request_timeout=kwargs.pop("request_timeout", None),
            flood_sleep_threshold=kwargs.pop("flood_sleep_threshold", None),
            retry=kwargs.pop("retry", None),
            without_updates=True,
            migrate_session=False,
            cdn_auth=True,
            media_transfer=transfer,
            **kwargs,
        )


def _media_request_weight(raw_request: object) -> int:
    """Estimate scheduler byte weight from request payload, limit or the default unit.

    Args:
        raw_request: Raw request inspected for a nonempty ``bytes`` payload or positive ``limit`` field.
    """
    payload = getattr(raw_request, "bytes", None)
    if isinstance(payload, bytes | bytearray | memoryview) and payload:
        return len(payload)
    limit = getattr(raw_request, "limit", None)
    if isinstance(limit, int) and limit > 0:
        return limit
    return MEDIA_SCHEDULER_UNIT


class _MediaSenderPool:
    """Grow-only, least-loaded pool of independent media sender lanes for one DC and direction.

    Args:
        client: Client that creates and invokes per-lane senders.
        lane_count: Initial requested lane count; at least one lane is created.
        kind: Transfer direction shared by every lane.
        dc_id: Datacenter shared by every lane in this pool.
    """

    def __init__(self, client: Client, lane_count: int, *, kind: str, dc_id: int) -> None:
        """Create at least one lane and optionally start its idle reaper.

        Args:
            client: Client used to construct every lane sender.
            lane_count: Initial requested number of lanes, clamped to one minimum.
            kind: Transfer direction attached to pool telemetry and scheduling.
            dc_id: Datacenter ID attached to all created lanes.
        """
        self._client = client
        self._kind = kind
        self._dc_id = dc_id
        self._generation = client._session_generation
        self._lanes: list[_MediaSenderLane] = [
            _MediaSenderLane(client, index, kind=kind, dc_id=dc_id) for index in range(max(1, lane_count))
        ]
        self._next_lane_index = 0
        self._idle_reaper: asyncio.Task[None] | None = None
        self._closing = False
        idle_close = client.config.media_idle_close
        if idle_close is not None:
            self._idle_reaper = asyncio.create_task(self._reap_idle_lanes(idle_close))
        record_metric(
            "client.media_lane_pool_created",
            1,
            attributes={"kind": self._kind, "dc_id": self._dc_id, "lanes": len(self._lanes)},
        )

    def ensure_lanes(self, lane_count: int) -> None:
        """Grow the lane set to ``lane_count`` without orphaning in-flight requests.

        Args:
            lane_count: Requested minimum lane count; smaller values leave the grow-only pool unchanged.
        """
        # Grow-only: shrinking would orphan in-flight requests; idle lanes are
        # closed by the reaper instead.
        while len(self._lanes) < lane_count:
            self._lanes.append(_MediaSenderLane(self._client, len(self._lanes), kind=self._kind, dc_id=self._dc_id))
            record_metric(
                "client.media_lane_pool_resized",
                1,
                attributes={"kind": self._kind, "dc_id": self._dc_id, "lanes": len(self._lanes)},
            )

    async def prewarm(self) -> None:
        """Open lane senders in parallel, deferring any remaining initialization to their first RPC."""
        results = await asyncio.gather(*(lane.ensure_sender() for lane in tuple(self._lanes)), return_exceptions=True)
        for result in results:
            if isinstance(result, BaseException):
                # Lazily rebuilt on first use; prewarm is best-effort.
                record_metric(
                    "client.media_lane_prewarm_errors",
                    1,
                    attributes={"kind": self._kind, "dc_id": self._dc_id, "error_type": type(result).__name__},
                )

    async def invoke(
        self,
        raw_request: object,
        *,
        request_timeout: float | None = None,
        flood_sleep_threshold: int | None = None,
        retry: bool | None = None,
        quick_ack: bool = False,
        quick_ack_callback: Callable[[QuickAckReceipt], None] | None = None,
        media_transfer: MediaTransfer | None = None,
    ) -> object:
        """Acquire the least-loaded lane, invoke one request and release it afterward.

        Args:
            raw_request: Generated media request sent through the selected lane.
            request_timeout: Optional request timeout forwarded to shared invocation logic.
            flood_sleep_threshold: Optional flood-wait ceiling forwarded to shared invocation logic.
            retry: Optional retry eligibility override forwarded to shared invocation logic.
            quick_ack: Whether the caller requested a transport acknowledgement.
            quick_ack_callback: Optional receipt callback retained across a redirected request.
            media_transfer: Per-DC scheduler budget to acquire separately for each wire attempt.
        """
        weight = _media_request_weight(raw_request)
        single_part = (
            media_transfer is not None and media_transfer.total_size is not None and media_transfer.total_size <= weight
        )
        lane = self._acquire_lane(weight, single_part=single_part)

        async def ensure_sender() -> RawSender:
            """Select a lane and enable large-envelope workers for concurrent media traffic"""
            sender = await lane.ensure_sender()
            if (
                isinstance(sender, MTProtoSender)
                and self._kind != "stats"
                and ((not single_part and len(self._lanes) > 1) or self._client.config.media_crypto_workers is not None)
            ):
                sender._envelope_workers = self._client._media_workers
            return sender

        try:
            if media_transfer is not None and media_transfer.dc_id != self._dc_id:
                raise _MediaRouteChanged
            record_metric(
                "client.media_lane_requests",
                1,
                attributes={"kind": self._kind, "dc_id": self._dc_id, "lane": lane.index},
            )
            return await self._client._invoke_via_sender(
                raw_request,
                ensure_sender=ensure_sender,
                drop_sender=lane.drop_sender,
                request_timeout=request_timeout,
                flood_sleep_threshold=flood_sleep_threshold,
                retry=retry,
                quick_ack=quick_ack,
                quick_ack_callback=quick_ack_callback,
                without_updates=True,
                migrate_session=False,
                media_transfer=media_transfer,
            )
        finally:
            lane.active_requests -= 1
            lane.active_bytes -= weight
            lane.touch()

    async def close(self) -> None:
        """Stop idle reaping and close every lane sender."""
        self._closing = True
        reaper = self._idle_reaper
        self._idle_reaper = None
        reaper_error: BaseException | None = None
        if reaper is not None:
            if not reaper.done():
                reaper.cancel()
            try:
                await reaper
            except asyncio.CancelledError:
                pass
            except BaseException as exc:
                reaper_error = exc
        results = await asyncio.gather(*(lane.close() for lane in tuple(self._lanes)), return_exceptions=True)
        if reaper_error is not None:
            raise reaper_error
        for result in results:
            if isinstance(result, BaseException):
                raise result

    async def _reap_idle_lanes(self, idle_close: float) -> None:
        """Periodically close inactive lane senders after ``idle_close`` seconds.

        Args:
            idle_close: Seconds of zero active requests before a connected lane sender is dropped.
        """
        tick = max(0.05, min(idle_close / 4, 30.0))
        while not self._closing:
            await asyncio.sleep(tick)
            now = time.monotonic()
            for lane in tuple(self._lanes):
                if lane.active_requests == 0 and lane.has_sender and now - lane.last_used >= idle_close:
                    await lane.drop_sender(reason="idle")

    def _acquire_lane(self, weight: int, *, single_part: bool) -> _MediaSenderLane:
        """Reserve a lane synchronously so cancellation can always return its load on this loop.

        Args:
            weight: Unrounded payload or expected response size of the request.
            single_part: Whether this request can carry the whole transfer.
        """
        if self._closing or self._generation != self._client._session_generation:
            raise ConnectionError("media pool belongs to an inactive login")
        count = len(self._lanes)
        start = self._next_lane_index
        lane = self._lanes[start]
        for offset in range(1, count):
            if not lane.active_requests:
                break
            candidate = self._lanes[(start + offset) % count]
            if candidate.active_requests < lane.active_requests:
                lane = candidate
        if count > 1 and (single_part or lane.active_requests) and not lane.ready:
            lane = self._prefer_ready_lane(lane, weight, single_part=single_part)
        self._next_lane_index = (lane.index + 1) % count
        lane.active_requests += 1
        lane.active_bytes += weight
        lane.touch()
        return lane

    def _prefer_ready_lane(self, lane: _MediaSenderLane, weight: int, *, single_part: bool) -> _MediaSenderLane:
        """Compare a cold lane with available connections without reserving any scheduler capacity.

        Args:
            lane: Least busy lane in rotation, currently disconnected or opening.
            weight: Unrounded payload or expected response size.
            single_part: Whether this request can carry the whole transfer.
        """
        warm: _MediaSenderLane | None = None
        count = len(self._lanes)
        for offset in range(count):
            candidate = self._lanes[(self._next_lane_index + offset) % count]
            if candidate.active_requests >= self._client.config.max_pending_rpcs:
                continue
            if not candidate.active_requests and candidate.has_sender and not lane.has_sender:
                lane = candidate
            if (warm is None or candidate.active_bytes < warm.active_bytes) and candidate.ready:
                if not candidate.active_requests:
                    return candidate
                warm = candidate
        if warm is None:
            return lane
        # A burst of small requests can leave a connected lane with less work than one large part still connecting
        if warm.active_bytes < lane.active_bytes:
            return warm
        # Reuse one connection for up to four tiny parts, allowing a unit of extra work while a larger request connects
        if (
            single_part
            and weight <= MEDIA_SCHEDULER_UNIT
            and (warm.active_requests < 4 or lane.active_bytes >= MEDIA_SCHEDULER_UNIT)
            and warm.active_bytes + weight <= lane.active_bytes + MEDIA_SCHEDULER_UNIT
        ):
            return warm
        return lane


class _MediaSenderLane:
    """One lazily connected media sender with serialized replacement and activity tracking.

    Args:
        client: Client used to construct this lane's sender.
        index: Stable zero-based lane index within its pool.
        kind: Transfer direction for metrics and sender construction.
        dc_id: Datacenter hosting this lane's sender.
    """

    def __init__(self, client: Client, index: int, *, kind: str, dc_id: int) -> None:
        """Create an unconnected lane identified within its pool.

        Args:
            client: Client used to build a sender lazily.
            index: Stable lane index used for selection and telemetry.
            kind: Transfer direction shared with the pool.
            dc_id: Datacenter assigned to this lane.
        """
        self._client = client
        self._index = index
        self._kind = kind
        self._dc_id = dc_id
        self._sender: RawSender | None = None
        self._lock = asyncio.Lock()
        self.active_requests = 0
        self.active_bytes = 0
        self.last_used = time.monotonic()

    @property
    def index(self) -> int:
        """Zero-based immutable lane index within its pool."""
        return self._index

    @property
    def has_sender(self) -> bool:
        """Whether a sender object is currently attached to this lane."""
        return self._sender is not None

    @property
    def ready(self) -> bool:
        """Whether the existing connection can accept traffic without opening or reconnecting"""
        sender = self._sender
        if sender is None or not sender.is_connected:
            return False
        return self._client._origin_sender_usable(sender) and not _sender_fatal_pending(sender)

    def touch(self) -> None:
        """Refresh the monotonic timestamp used by the pool's idle reaper."""
        self.last_used = time.monotonic()

    async def ensure_sender(self) -> RawSender:
        """Return a usable lane sender, replacing a fatal or disconnected one."""
        sender = self._sender
        if sender is not None and self._client._origin_sender_usable(sender) and not _sender_fatal_pending(sender):
            return sender
        async with self._lock:
            sender = self._sender
            if sender is not None:
                take_fatal = getattr(sender, "take_fatal_error", None)
                fatal = take_fatal() if callable(take_fatal) else None
                if fatal is None and self._client._origin_sender_usable(sender):
                    # Mid-reconnect senders self-heal on the next request; rebuilding
                    # the lane would churn sessions on every server-side close.
                    return sender
                if fatal is not None:
                    record_metric(
                        "client.media_lane_fatal_errors",
                        1,
                        attributes={
                            "kind": self._kind,
                            "dc_id": self._dc_id,
                            "lane": self._index,
                            "error_type": type(fatal).__name__,
                        },
                    )
                self._sender = None
                await sender.disconnect()
                record_metric(
                    "client.media_lane_drops",
                    1,
                    attributes={
                        "kind": self._kind,
                        "dc_id": self._dc_id,
                        "lane": self._index,
                        "reason": "fatal" if fatal is not None else "disconnected",
                    },
                )
            if self._kind == "stats":
                self._sender = await self._client._build_foreign_media_sender(self._dc_id, allow_media_only=False)
            else:
                self._sender = await self._client._build_media_sender(self._dc_id)
            self.touch()
            record_metric(
                "client.media_lane_builds",
                1,
                attributes={"kind": self._kind, "dc_id": self._dc_id, "lane": self._index},
            )
            return self._sender

    async def drop_sender(self, expected: RawSender | None = None, *, reason: str = "drop") -> None:
        """Detach and disconnect this lane's sender unless ``expected`` is stale.

        Args:
            expected: Optional sender that must still be current before it is dropped.
            reason: Telemetry reason for the drop, defaulting to ``"drop"``.
        """
        async with self._lock:
            sender = self._sender
            if expected is not None and sender is not expected:
                # The lane was already rebuilt for other requests; disconnecting the
                # stale caller's sender here would kill the replacement's traffic.
                record_metric(
                    "client.media_lane_drop_skipped",
                    1,
                    attributes={"kind": self._kind, "dc_id": self._dc_id, "lane": self._index, "reason": reason},
                )
                return
            self._sender = None
        if sender is not None:
            await sender.disconnect()
            record_metric(
                "client.media_lane_drops",
                1,
                attributes={"kind": self._kind, "dc_id": self._dc_id, "lane": self._index, "reason": reason},
            )

    async def close(self) -> None:
        """Close this lane by dropping its current sender."""
        await self.drop_sender(reason="close")
