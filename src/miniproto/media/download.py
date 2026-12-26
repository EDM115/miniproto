"""Download ordered Telegram media ranges with retries, hash checks and range caching."""

from __future__ import annotations

import asyncio
import hashlib
import inspect
import io
import logging
import os
import random
import stat
import tempfile
import time
from bisect import bisect_left, bisect_right
from collections import OrderedDict, deque
from collections.abc import AsyncGenerator, Awaitable, Callable
from contextlib import suppress
from dataclasses import dataclass, replace
from functools import partial
from heapq import merge
from pathlib import Path
from typing import Any, BinaryIO, cast

from miniproto._media_metadata import document_file_name, largest_photo_size
from miniproto.errors import (
    ClientDisconnected,
    FloodWait,
    InternalServerError,
    RequestTimeout,
    RpcError,
    RpcTimeout,
    TransportFlood,
)
from miniproto.file_id import _is_protected_media, is_file_id, media_from_file_id, try_encode_file_id
from miniproto.media._io import run_io
from miniproto.media.cdn import CdnRedirect, _aligned_hash_range, cdn_redirect_from_raw, get_cdn_file_part
from miniproto.media.retry import backoff_delay
from miniproto.media.upload import ProgressCallback
from miniproto.observability import emit_event, get_logger, record_metric
from miniproto.raw import functions, types
from miniproto.types import Media, Message

type Destination = str | os.PathLike[str] | BinaryIO | None


class MediaDownloadError(RuntimeError):
    """Raised when a requested media range cannot be downloaded or materialized."""


class MediaIntegrityError(MediaDownloadError):
    """Raised when declared file hashes or download-range invariants are violated.

    Args:
        reason: Machine-readable explanation of the integrity failure.
        offset: First affected media byte offset.
        limit: Number of affected bytes.
    """

    def __init__(self, reason: str, *, offset: int, limit: int) -> None:
        """Record the corrupted interval and format the transfer error message.

        Args:
            reason: Integrity-failure classification included in the exception message.
            offset: First affected byte offset.
            limit: Number of affected bytes.
        """
        self.offset = offset
        self.limit = limit
        self.reason = reason
        super().__init__(f"media integrity {reason} at offset {offset} for {limit} bytes")


type RawInvoker = Callable[..., Awaitable[object]]
type DownloadRetryObserver = Callable[[Exception, int], Awaitable[None] | None]
type FileReferenceRefresher = Callable[[object], Awaitable[object] | object]
type Clock = Callable[[], float]
type SleepFunc = Callable[[float], Awaitable[None]]
type _ReadyPart = tuple[bytes, int, bool]
type _PartTask = asyncio.Task[tuple[int, _ReadyPart]]
_LOGGER = get_logger("media.download")
MAX_DOWNLOAD_CHUNK_SIZE = 1024 * 1024
# Six concurrent 512 KiB parts can overlap network latency within the default 8 MiB byte window
DEFAULT_DOWNLOAD_PART_SIZE = 512 * 1024
DEFAULT_DOWNLOAD_CONCURRENCY = 6
DEFAULT_DOWNLOAD_IN_FLIGHT_BYTES = 8 * 1024 * 1024
DEFAULT_RANGE_CACHE_BYTES = 64 * 1024 * 1024
DEFAULT_ADAPTIVE_PART_SIZE_MIN_BYTES = 8 * 1024 * 1024
_MIB = 1024 * 1024
_ALIGNMENT = 4096
_PRECISE_ALIGNMENT = 1024
_MAX_BACKGROUND_PREFETCHES = 32
_MAX_INLINE_CACHE_HITS = 64
# Eligible flood waits use a separate retry cap, up to 16 waits per part plus retry jitter
MAX_FLOOD_RETRIES_PER_PART = 16
_MIN_FLOOD_SLEEP_S = 1.0
_FLOOD_SLEEP_JITTER_S = 0.3
_MAX_LAUNCH_PACE_INTERVAL_S = 0.25
_STAGGER_FLOOR = 0.003
_PROGRESS_MIN_INTERVAL = 0.25
_PROGRESS_MAX_PARTS = 8


@dataclass(frozen=True, slots=True)
class MediaDownloadResult:
    """Completed materialized-download metadata and optional in-memory payload.

    Attributes:
        bytes_downloaded: Bytes committed for this operation, including resumed bytes.
        offset: Requested starting byte offset.
        destination: Output path, caller-owned stream or the internal ``BytesIO`` for an in-memory download.
        data: Downloaded bytes only when the destination was omitted.
        raw_location: Effective raw location, potentially refreshed after a stale reference.
    """

    bytes_downloaded: int
    offset: int
    destination: Path | BinaryIO | None = None
    data: bytes | None = None
    raw_location: object | None = None


@dataclass(slots=True)
class _DestinationHandle:
    """Internal ownership, rollback and data-extraction policy for an output handle.

    Attributes:
        handle: Open binary output receiving downloaded bytes.
        path: Owned filesystem path or ``None`` for caller-owned/in-memory streams.
        should_close: Whether transfer cleanup closes ``handle``.
        discard_on_failure: Whether an owned in-memory buffer is emptied on failure.
        existing_bytes: Original byte length of a resumed destination.
        get_data: Callback returning bytes only for an internally owned memory buffer.
        restore_on_failure: Optional rollback callback for a caller-provided ``BytesIO``.
        temporary_path: Private sibling holding an unpublished download.
        publication_path: Resolved target of an atomic replacement, preserving caller symlinks.
        resume_tail: Original unaligned suffix restored if the resumed download fails.
    """

    handle: BinaryIO
    path: Path | None
    should_close: bool
    discard_on_failure: bool
    existing_bytes: int
    get_data: Callable[[], bytes | None]
    restore_on_failure: Callable[[], None] | None = None
    temporary_path: Path | None = None
    publication_path: Path | None = None
    resume_tail: bytes = b""


@dataclass(slots=True)
class _DownloadWriterStats:
    """Internal aggregate queueing and write timing emitted as download metrics.

    Attributes:
        queued_seconds: Cumulative seconds writes spent awaiting the writer worker.
        write_seconds: Cumulative seconds spent performing writes and flushes.
        writes: Number of successfully committed write requests.
    """

    queued_seconds: float = 0.0
    write_seconds: float = 0.0
    writes: int = 0


@dataclass(slots=True)
class _WriteRequest:
    """Internal asynchronous destination-write request with its completion future.

    Attributes:
        offset: Byte seek offset for a non-sequential destination.
        payload: Downloaded bytes to write, the buffer is not zeroized after use.
        queued_at: Monotonic timestamp used to accumulate queue delay in seconds.
        acknowledgement: Future completed when the payload is committed or fails.
    """

    offset: int
    payload: bytes
    queued_at: float
    acknowledgement: asyncio.Future[None]


def _validate_concurrent_payload(request_offset: int, payload: bytes, *, expect_limit: int, target_end: int) -> bytes:
    """Trim allowed overreads and reject gaps in a concurrently requested target range.

    Args:
        request_offset: Start byte of the request that produced ``payload``.
        payload: Raw response bytes, retained by the caller after any allowed trim.
        expect_limit: Exact bytes needed from this request within the target range.
        target_end: Exclusive end byte of the caller's requested interval.
    """
    if request_offset < 0 or expect_limit < 0 or request_offset + expect_limit > target_end:
        raise ValueError("concurrent download range is outside the target interval")
    received = len(payload)
    if received > expect_limit:
        payload = payload[:expect_limit]
    if len(payload) != expect_limit:
        raise MediaDownloadError(
            f"concurrent download chunk at offset {request_offset} expected "
            f"{expect_limit} bytes but received {received}"
        )
    return payload


class DownloadRangeCache:
    """Async LRU cache that shares exact media-range fetches and limits background prefetch tasks.

    Args:
        max_bytes: Maximum completed payload bytes retained by the LRU, defaults to :data:`DEFAULT_RANGE_CACHE_BYTES`. Pending fetches have a separate lifetime and do not count against this capacity.
        max_entries: Maximum completed ranges retained by the LRU, defaults to 4096, independently limiting entry metadata.

    Resource Semantics:
        Entries use ``(SHA-256(key), offset, limit)``, keeping identity metadata fixed at 32 bytes per key. Pending fetches use the same bounded identities, their count follows caller concurrency. Cancelling a waiter leaves the shared fetch running. Downloads borrow this cache and do not clear it when they finish or close. Keep the fetch's invoker available until its work finishes or ``clear()`` cancels and joins it. Cached payloads are not zeroized.
    """

    def __init__(self, *, max_bytes: int = DEFAULT_RANGE_CACHE_BYTES, max_entries: int = 4096) -> None:
        """Initialize an empty bounded cache.

        Args:
            max_bytes: Positive aggregate byte capacity for cached payloads.
            max_entries: Positive count limit for completed ranges, independent of payload capacity.

        Raises:
            ValueError: ``max_bytes`` or ``max_entries`` is not positive.
        """
        if max_bytes <= 0:
            raise ValueError("range cache max_bytes must be positive")
        max_entries = int(max_entries)
        if max_entries <= 0:
            raise ValueError("range cache max_entries must be positive")
        self.max_bytes = int(max_bytes)
        self.max_entries = max_entries
        self._entries: OrderedDict[tuple[bytes, int, int], bytes] = OrderedDict()
        self._pending: dict[tuple[bytes, int, int], asyncio.Task[bytes]] = {}
        self._background: set[asyncio.Task[None]] = set()
        self._size = 0
        self._generation = 0
        self._lock = asyncio.Lock()

    @staticmethod
    def _digest(key: str) -> bytes:
        """Hash the full caller identity without retaining its original text.

        Args:
            key: Complete caller-supplied media identity.
        """
        return hashlib.sha256(key.encode("utf-8", errors="surrogatepass")).digest()

    async def get(self, key: str, offset: int, limit: int) -> bytes | None:
        """Return and refresh an exact cached range or ``None`` on a cache miss.

        Args:
            key: Stable media identity partitioning cache entries.
            offset: Exact starting byte offset of the desired range.
            limit: Exact requested byte length.
        """
        return await self._get((self._digest(key), offset, limit))

    async def _get(self, cache_key: tuple[bytes, int, int]) -> bytes | None:
        """Look up an already bounded identity and refresh its LRU position.

        Args:
            cache_key: Normalized digest, offset and length tuple.
        """
        async with self._lock:
            payload = self._cached(cache_key)
            if payload is None:
                record_metric("media.download.range_cache_misses", 1)
            return payload

    def _cached(self, cache_key: tuple[bytes, int, int]) -> bytes | None:
        """Refresh an exact completed entry in one uninterrupted event-loop turn.

        Args:
            cache_key: Normalized digest, offset and length tuple.
        """
        payload = self._entries.get(cache_key)
        if payload is not None:
            self._entries.move_to_end(cache_key)
            record_metric("media.download.range_cache_hits", 1)
        return payload

    async def put(self, key: str, offset: int, limit: int, payload: bytes) -> None:
        """Store a non-empty fitting range and evict least-recently-used entries.

        Args:
            key: Stable media identity partitioning cache entries.
            offset: Exact starting byte offset represented by ``payload``.
            limit: Wire request length associated with the cache key.
            payload: Non-empty response bytes, oversized payloads are skipped and buffers are not zeroized.
        """
        if not payload or len(payload) > self.max_bytes:
            return
        await self._put((self._digest(key), offset, limit), payload)

    async def _put(self, cache_key: tuple[bytes, int, int], payload: bytes, *, generation: int | None = None) -> None:
        """Retain a fitting range under the payload and completed-entry limits.

        Args:
            cache_key: Normalized digest, offset and length tuple.
            payload: Response bytes to admit under the payload budget.
            generation: Cache lifetime under which a shared fetch started, absent for explicit writes.
        """
        async with self._lock:
            # A producer may catch cancellation during shutdown and still return bytes
            if generation is not None and generation != self._generation:
                raise asyncio.CancelledError
            if not payload or len(payload) > self.max_bytes:
                return
            previous = self._entries.pop(cache_key, None)
            if previous is not None:
                self._size -= len(previous)
            self._entries[cache_key] = payload
            self._size += len(payload)
            self._trim()

    def _resize(self, max_bytes: int) -> None:
        """Adjust a client's completed range budget without cancelling active readers.

        Args:
            max_bytes: Validated positive capacity for subsequent operations on this event loop.
        """
        self.max_bytes = max_bytes
        if self._size > max_bytes:
            self._trim()

    def _trim(self) -> None:
        """Evict the least recent entries under both limits in one event-loop turn."""
        while self._size > self.max_bytes or len(self._entries) > self.max_entries:
            _old_key, old_payload = self._entries.popitem(last=False)
            self._size -= len(old_payload)
        record_metric("media.download.range_cache_bytes", self._size, unit="bytes")

    async def _discard_invalid(self, cache_key: tuple[bytes, int, int], payload: bytes) -> None:
        """Remove a failed verification result without evicting a concurrent replacement.

        Args:
            cache_key: Normalized digest, offset and length tuple of the failed range.
            payload: Exact object rejected by the verifier.
        """
        async with self._lock:
            if self._entries.get(cache_key) is payload:
                del self._entries[cache_key]
                self._size -= len(payload)
                record_metric("media.download.range_cache_bytes", self._size, unit="bytes")

    async def get_or_fetch(self, key: str, offset: int, limit: int, fetch: Callable[[], Awaitable[bytes]]) -> bytes:
        """Return a cached range or await one task shared by concurrent callers.

        Args:
            key: Stable media identity partitioning cache entries.
            offset: Exact starting byte offset of the desired range.
            limit: Exact wire request length used in the cache key.
            fetch: Async producer called once when no cache entry or pending task exists.

        Cancellation Semantics:
            Each waiter shields the shared owner task, so cancelling one caller
            does not cancel the producer or other waiters. Explicit cache
            clearing still cancels pending producers.
        """
        cache_key = (self._digest(key), offset, limit)
        del key
        return await self._get_or_fetch(cache_key, fetch)

    async def _get_or_fetch(self, cache_key: tuple[bytes, int, int], fetch: Callable[[], Awaitable[bytes]]) -> bytes:
        """Deduplicate a fetch while retaining only its bounded identity.

        Args:
            cache_key: Normalized digest, offset and length tuple.
            fetch: Shared producer used when no completed or pending range exists.
        """
        cached = await self._get(cache_key)
        if cached is not None:
            return cached

        async def run_fetch() -> bytes:
            """Populate the cache and retire this key's shared owner task."""
            try:
                payload = await fetch()
                await self._put(cache_key, payload, generation=generation)
                return payload
            finally:
                current = asyncio.current_task()
                async with self._lock:
                    if self._pending.get(cache_key) is current:
                        del self._pending[cache_key]

        async with self._lock:
            task = self._pending.get(cache_key)
            if task is None:
                generation = self._generation
                task = asyncio.create_task(run_fetch())
                self._pending[cache_key] = task
                record_metric("media.download.range_cache_fetches", 1)
            else:
                record_metric("media.download.range_cache_deduped", 1)
        return await asyncio.shield(task)

    def prefetch(self, key: str, offset: int, limit: int, fetch: Callable[[], Awaitable[bytes]]) -> None:
        """Schedule a best-effort cached fetch, skipping it when 32 background tasks are active.

        Args:
            key: Stable media identity partitioning cache entries.
            offset: Starting byte of the speculative range.
            limit: Requested speculative range length.
            fetch: Async producer used if this range is not cached or pending.
        """
        self._prefetch((self._digest(key), offset, limit), fetch)

    def _prefetch(self, cache_key: tuple[bytes, int, int], fetch: Callable[[], Awaitable[bytes]]) -> bool:
        """Schedule one speculative fetch or stop planning when the background budget is full.

        Args:
            cache_key: Normalized digest, offset and length tuple.
            fetch: Producer for a missing range.
        """
        if len(self._background) >= _MAX_BACKGROUND_PREFETCHES:
            record_metric("media.download.range_cache_prefetch_skipped", 1)
            return False

        async def run() -> None:
            """Populate the cache and convert prefetch failures into telemetry only."""
            try:
                await self._get_or_fetch(cache_key, fetch)
            except Exception:
                record_metric("media.download.range_cache_prefetch_errors", 1)

        task = asyncio.create_task(run())
        self._background.add(task)
        task.add_done_callback(self._background.discard)
        return True

    async def clear(self) -> None:
        """Evict all values and cancel deduplicated or background cache tasks."""
        async with self._lock:
            self._generation += 1
            current = asyncio.current_task()
            pending = tuple(task for task in self._pending.values() if task is not current)
            background = tuple(task for task in self._background if task is not current)
            self._pending.clear()
            self._background.clear()
            self._entries.clear()
            self._size = 0
        for task in (*pending, *background):
            task.cancel()
        if pending or background:
            await asyncio.gather(*pending, *background, return_exceptions=True)


class _PlainFileHashVerifier:
    """Internal demand-loaded verifier for Telegram plain-file SHA-256 intervals."""

    _MAX_HASH_REQUESTS = 32
    _MAX_HASH_INTERVAL = MAX_DOWNLOAD_CHUNK_SIZE
    # Local resource limits, independent of Telegram's hash interval sizes and the plaintext cache
    _MAX_HASH_RESPONSE_ITEMS = 4096
    _MAX_RETAINED_HASHES = 65536

    def __init__(
        self,
        invoke: RawInvoker,
        *,
        location_state: _DownloadLocationState,
        precise: bool,
        cdn_supported: bool,
        request_timeout: float | None,
        max_retries: int,
        flood_sleep_threshold: int | None,
        reference_deduper: _FileReferenceRefreshDeduper,
        file_reference_refresher: FileReferenceRefresher | None,
        max_cached_bytes: int,
    ) -> None:
        """Configure metadata, refreshed-location and bounded verified-payload state.

        Args:
            invoke: Raw RPC invoker for file hashes and missing validation ranges.
            location_state: Mutable active location used to reject stale verification state.
            precise: Whether validation range requests use 1 KiB protocol alignment.
            cdn_supported: Whether nested recovery requests may follow CDN redirects.
            request_timeout: Optional per-RPC timeout in seconds.
            max_retries: Non-flood transient retry budget for nested range recovery.
            flood_sleep_threshold: Largest server flood wait retried during recovery.
            reference_deduper: Shared stale-reference refresh coordinator.
            file_reference_refresher: Optional callback renewing stale file locations.
            max_cached_bytes: Retained verified-payload cap in bytes, with a minimum of one MiB.
        """
        self._invoke = invoke
        self._location_state = location_state
        self._precise = precise
        self._cdn_supported = cdn_supported
        self._request_timeout = request_timeout
        self._max_retries = max_retries
        self._flood_sleep_threshold = flood_sleep_threshold
        self._reference_deduper = reference_deduper
        self._file_reference_refresher = file_reference_refresher
        self._max_cached_bytes = max(MAX_DOWNLOAD_CHUNK_SIZE, max_cached_bytes)
        self._identity: tuple[object, ...] | None = None
        self._hashes: dict[tuple[int, int], bytes] = {}
        self._hash_keys: list[tuple[int, int]] = []
        self._validated: OrderedDict[tuple[tuple[object, ...], int, int, bytes], bytes] = OrderedDict()
        self._validated_bytes = 0
        self._validation_tasks: dict[tuple[tuple[object, ...], int, int, bytes], _SharedRequest[bytes]] = {}
        self._metadata_lock = asyncio.Lock()

    async def verify(self, location: object, *, offset: int, payload: bytes) -> None:
        """Verify every byte of a plain response against stable Telegram hash intervals.

        Args:
            location: Raw location whose identity must stay stable while validating.
            offset: File byte offset of the first response byte.
            payload: Plain response bytes, verification caches retain bytes without zeroization.
        """
        if not payload:
            return
        try:
            await self._verify_for_location(location, offset, payload)
        except Exception as exc:
            if self._file_reference_refresher is None or not _is_file_reference_error(exc):
                raise
            record_metric("media.download.file_reference_refresh_attempts", 1)
            renewed = await self._location_state.refresh(
                reference_deduper=self._reference_deduper,
                refresher=self._file_reference_refresher,
                stale_location=location,
            )
            if _file_reference_bytes(renewed) == _file_reference_bytes(location):
                raise
            # A reference may expire during either metadata lookup or recovery of a partial interval
            await self._verify_for_location(renewed, offset, payload)

    async def _verify_for_location(self, location: object, offset: int, payload: bytes) -> None:
        """Check a response against metadata and recovery reads tied to one file reference.

        Args:
            location: Selected location with its current reference.
            offset: First byte in the original response.
            payload: Original response to check, including after a reference renewal.
        """
        end = offset + len(payload)
        identity = _plain_location_identity(location)
        await self._ensure_identity(identity)
        intervals = await self._ensure_hash_coverage(location, offset, end)
        self._assert_identity(identity, offset=offset, limit=len(payload))
        view = memoryview(payload)
        for hash_offset, hash_limit, expected_hash in intervals:
            hash_end = hash_offset + hash_limit
            if offset <= hash_offset and hash_end <= end:
                # Disjoint parts cannot reuse a fully contained interval, only recovered boundaries need caching
                block = view[hash_offset - offset : hash_end - offset]
                self._verify_digest(block, expected_hash, offset=hash_offset, limit=hash_limit)
                self._assert_identity(identity, offset=hash_offset, limit=hash_limit)
                continue
            verified = await self._validated_interval(identity, hash_offset, hash_limit, expected_hash)
            self._assert_identity(identity, offset=hash_offset, limit=hash_limit)
            overlap_start = max(offset, hash_offset)
            overlap_end = min(end, hash_end)
            verified_slice = memoryview(verified)[overlap_start - hash_offset : overlap_end - hash_offset]
            if not payload.startswith(verified_slice, overlap_start - offset, overlap_end - offset):
                raise MediaIntegrityError("mismatch", offset=overlap_start, limit=overlap_end - overlap_start)

    async def _ensure_identity(self, identity: tuple[object, ...]) -> None:
        """Discard cached metadata whenever the mutable file location changes identity.

        Args:
            identity: Normalized immutable fields of the current raw location.
        """
        async with self._metadata_lock:
            if self._identity == identity:
                return
            self._identity = identity
            self._hashes.clear()
            self._hash_keys.clear()
            self._validated.clear()
            self._validated_bytes = 0
            self._validation_tasks.clear()
            record_metric("media.download.plain_hash_cache_invalidations", 1)

    def check_eof(self, end: int) -> None:
        """Reject a short response when the origin has already declared further bytes.

        Args:
            end: Exclusive file position reached by an open-ended download.
        """
        if self._hash_keys:
            offset, limit = self._hash_keys[-1]
            if end < offset + limit:
                raise MediaIntegrityError("premature EOF", offset=end, limit=offset + limit - end)

    def _assert_identity(self, identity: tuple[object, ...], *, offset: int, limit: int) -> None:
        """Fail verification if concurrent reference refresh changed the source location.

        Args:
            identity: Expected normalized location identity.
            offset: Affected byte offset reported on mismatch.
            limit: Affected byte length reported on mismatch.
        """
        if self._identity != identity or _plain_location_identity(self._location_state.current) != identity:
            raise MediaIntegrityError("location changed during verification", offset=offset, limit=limit)

    async def _ensure_hash_coverage(self, location: object, start: int, end: int) -> tuple[tuple[int, int, bytes], ...]:
        """Fetch enough non-overlapping hash metadata to cover an interval or raise.

        Args:
            location: Current raw location for ``upload.getFileHashes`` requests.
            start: Inclusive byte offset requiring coverage.
            end: Exclusive byte offset requiring coverage.
        """
        async with self._metadata_lock:
            for _attempt in range(self._MAX_HASH_REQUESTS):
                covered = self._covering_intervals(start, end)
                if covered is not None:
                    return covered
                cursor = self._first_uncovered_offset(start, end)
                request = functions.UploadGetFileHashes(location=location, offset=cursor)
                record_metric("media.download.plain_hash_requests", 1)
                retries = _DownloadRetries(cursor, end - cursor, self._max_retries, self._flood_sleep_threshold)
                result = await retries.invoke(
                    self._invoke, request, request_timeout=self._request_timeout, retry=False, flood_sleep_threshold=0
                )
                if not isinstance(result, tuple | list) or not result:
                    raise MediaIntegrityError("hash coverage gap", offset=cursor, limit=end - cursor)
                before = len(self._hashes)
                self._remember_hashes(result, offset=cursor, limit=end - cursor)
                if len(self._hashes) == before:
                    raise MediaIntegrityError("hash response loop", offset=cursor, limit=end - cursor)
            covered = self._covering_intervals(start, end)
            if covered is not None:
                return covered
            cursor = self._first_uncovered_offset(start, end)
            raise MediaIntegrityError("hash response limit exceeded", offset=cursor, limit=end - cursor)

    def _remember_hashes(self, items: tuple[object, ...] | list[object], *, offset: int, limit: int) -> None:
        """Validate a bounded batch against neighboring intervals before retaining it.

        Args:
            items: Unordered candidate raw ``FileHash`` metadata objects.
            offset: First uncovered byte reported for resource-limit failures.
            limit: Uncovered range length reported for resource-limit failures.
        """
        if len(items) > self._MAX_HASH_RESPONSE_ITEMS:
            raise MediaIntegrityError("hash response item limit exceeded", offset=offset, limit=limit)
        pending: dict[tuple[int, int], bytes] = {}
        for item in items:
            if not isinstance(item, types.FileHash) or type(item.offset) is not int or type(item.limit) is not int:
                raise MediaIntegrityError("invalid hash metadata", offset=0, limit=0)
            hash_offset = item.offset
            hash_limit = item.limit
            digest = item.hash
            if (
                hash_offset < 0
                or hash_limit <= 0
                or hash_limit > self._MAX_HASH_INTERVAL
                or hash_offset + hash_limit > 1 << 63
                or not isinstance(digest, bytes)
                or len(digest) != 32
            ):
                raise MediaIntegrityError("invalid hash metadata", offset=max(0, hash_offset), limit=max(0, hash_limit))
            key = (hash_offset, hash_limit)
            existing = self._hashes.get(key, pending.get(key))
            if existing is not None:
                if existing != digest:
                    raise MediaIntegrityError("contradictory hash metadata", offset=hash_offset, limit=hash_limit)
                continue
            if len(self._hashes) + len(pending) >= self._MAX_RETAINED_HASHES:
                raise MediaIntegrityError("hash metadata limit exceeded", offset=offset, limit=limit)
            pending[key] = digest
        new_keys = sorted(pending)
        previous: tuple[int, int] | None = None
        for key in new_keys:
            if previous is not None:
                self._check_hash_overlap(previous, key)
            index = bisect_left(self._hash_keys, key)
            if index:
                self._check_hash_overlap(self._hash_keys[index - 1], key)
            if index < len(self._hash_keys):
                self._check_hash_overlap(key, self._hash_keys[index])
            previous = key
        if not new_keys:
            return
        if not self._hash_keys or self._hash_keys[-1] < new_keys[0]:
            self._hash_keys.extend(new_keys)
        else:
            self._hash_keys = list(merge(self._hash_keys, new_keys))
        self._hashes.update(pending)

    @staticmethod
    def _check_hash_overlap(left: tuple[int, int], right: tuple[int, int]) -> None:
        """Reject overlap between two distinct intervals ordered by starting offset.

        Args:
            left: Earlier interval's offset and byte length.
            right: Later interval's offset and byte length.
        """
        left_offset, left_limit = left
        right_offset, right_limit = right
        left_end = left_offset + left_limit
        if right_offset < left_end:
            raise MediaIntegrityError(
                "contradictory overlapping hash metadata",
                offset=right_offset,
                limit=min(left_end, right_offset + right_limit) - right_offset,
            )

    def _covering_intervals(self, start: int, end: int) -> tuple[tuple[int, int, bytes], ...] | None:
        """Return contiguous cached hash intervals spanning the target, if available.

        Args:
            start: Inclusive byte offset requiring coverage.
            end: Exclusive byte offset requiring coverage.
        """
        cursor = start
        result: list[tuple[int, int, bytes]] = []
        index = max(0, bisect_right(self._hash_keys, (start, self._MAX_HASH_INTERVAL)) - 1)
        for position in range(index, len(self._hash_keys)):
            offset, limit = self._hash_keys[position]
            interval_end = offset + limit
            if interval_end <= cursor:
                continue
            if offset > cursor:
                return None
            result.append((offset, limit, self._hashes[(offset, limit)]))
            cursor = interval_end
            if cursor >= end:
                return tuple(result)
        return None

    def _first_uncovered_offset(self, start: int, end: int) -> int:
        """Find the first byte in an interval not spanned by cached hash metadata.

        Args:
            start: Inclusive range start.
            end: Exclusive range end.
        """
        cursor = start
        index = max(0, bisect_right(self._hash_keys, (start, self._MAX_HASH_INTERVAL)) - 1)
        for position in range(index, len(self._hash_keys)):
            offset, limit = self._hash_keys[position]
            interval_end = offset + limit
            if interval_end <= cursor:
                continue
            if offset > cursor:
                break
            cursor = interval_end
            if cursor >= end:
                break
        return min(cursor, end)

    async def _validated_interval(
        self, identity: tuple[object, ...], offset: int, limit: int, expected_hash: bytes
    ) -> bytes:
        """Reuse or coalesce retrieval of one fully verified hash interval.

        Args:
            identity: Expected raw-location identity for the cached bytes.
            offset: Beginning of the hash interval.
            limit: Exact verified hash-interval byte length.
            expected_hash: SHA-256 digest required for the interval.
        """
        key = (identity, offset, limit, expected_hash)
        cached = self._validated.get(key)
        if cached is not None:
            self._validated.move_to_end(key)
            return cached
        shared = self._validation_tasks.get(key)
        if shared is None or shared.task.cancelling():
            shared = _SharedRequest(
                asyncio.create_task(self._fetch_and_verify_interval(identity, offset, limit, expected_hash))
            )
            self._validation_tasks[key] = shared
        try:
            payload = await shared.wait()
        finally:
            if not shared.waiters and self._validation_tasks.get(key) is shared:
                self._validation_tasks.pop(key)
        self._assert_identity(identity, offset=offset, limit=limit)
        self._remember_validated(key, payload)
        return payload

    async def _fetch_and_verify_interval(
        self, identity: tuple[object, ...], offset: int, limit: int, expected_hash: bytes
    ) -> bytes:
        """Download every fragment of a hash interval before validating its digest.

        Args:
            identity: Location identity that must remain stable through recovery.
            offset: Beginning of the full hash interval.
            limit: Exact full hash-interval byte length.
            expected_hash: SHA-256 digest for the assembled interval.
        """
        cursor = offset
        remaining = limit
        chunks: list[bytes] = []
        while remaining > 0:
            self._assert_identity(identity, offset=cursor, limit=remaining)
            # FileHash intervals have byte granularity, only upload.getFile needs alignment
            if self._precise:
                skip = cursor % _PRECISE_ALIGNMENT
                wire_offset = cursor - skip
                target = (skip + remaining + _PRECISE_ALIGNMENT - 1) // _PRECISE_ALIGNMENT * _PRECISE_ALIGNMENT
                wire_limit = _legal_request_limit(wire_offset, target, precise=True)
                assert wire_limit is not None
            else:
                wire_offset, wire_limit = _aligned_hash_range(cursor, cursor + remaining)
                skip = cursor - wire_offset
            # The verifier renews the reference and restarts the entire check if this request expires
            result = await _download_part(
                self._invoke,
                location_state=self._location_state,
                offset=wire_offset,
                limit=wire_limit,
                precise=self._precise,
                cdn_supported=self._cdn_supported,
                request_timeout=self._request_timeout,
                max_retries=self._max_retries,
                flood_sleep_threshold=self._flood_sleep_threshold,
            )
            payload = result.bytes if isinstance(result, types.UploadFile) else result
            self._assert_identity(identity, offset=cursor, limit=remaining)
            take = min(remaining, wire_limit - skip)
            if len(payload) < skip + take:
                received = max(0, len(payload) - skip)
                raise MediaIntegrityError(
                    "hash interval coverage gap", offset=cursor + received, limit=remaining - received
                )
            chunks.append(payload[skip : skip + take])
            cursor += take
            remaining -= take
        verified = b"".join(chunks)
        self._verify_digest(verified, expected_hash, offset=offset, limit=limit)
        return verified

    @staticmethod
    def _verify_digest(payload: bytes | memoryview, expected_hash: bytes, *, offset: int, limit: int) -> None:
        """Check one complete interval against its declared SHA-256 digest.

        Args:
            payload: Complete byte interval to hash, read without copying or zeroization.
            expected_hash: Expected SHA-256 digest bytes.
            offset: Interval start reported if hashes differ.
            limit: Interval length reported if hashes differ.
        """
        if hashlib.sha256(payload).digest() != expected_hash:
            record_metric("media.download.plain_hash_mismatches", 1)
            raise MediaIntegrityError("hash mismatch", offset=offset, limit=limit)
        record_metric("media.download.plain_hash_verified_bytes", limit, unit="bytes")

    def _remember_validated(self, key: tuple[tuple[object, ...], int, int, bytes], payload: bytes) -> None:
        """Insert verified bytes into the bounded LRU payload cache.

        Args:
            key: Location identity, interval and expected-hash cache key.
            payload: Verified bytes retained until LRU eviction, buffers are not zeroized.
        """
        previous = self._validated.pop(key, None)
        if previous is not None:
            self._validated_bytes -= len(previous)
        self._validated[key] = payload
        self._validated_bytes += len(payload)
        while self._validated_bytes > self._max_cached_bytes and self._validated:
            _old_key, old_payload = self._validated.popitem(last=False)
            self._validated_bytes -= len(old_payload)


def _legal_request_limit(offset: int, max_bytes: int, *, precise: bool) -> int | None:
    """Largest protocol-legal ``upload.getFile`` limit at ``offset``.

    Telegram rules (core.telegram.org/api/files) require offsets and limits divisible by 4096 without ``precise``, and limits that divide one MiB. Precise mode requires multiples of 1024. Both modes keep each request within one MiB boundary. This helper bounds the request limit. Callers must supply an aligned offset.

    Args:
        offset: Requested byte offset at which protocol alignment is evaluated.
        max_bytes: Maximum caller-desired request length before protocol restrictions.
        precise: Select 1 KiB precise mode instead of ordinary 4 KiB constraints.

    Returns:
        The largest fitting limit, or ``None`` when no aligned request fits. The caller can defer the request or overfetch and trim its tail.
    """
    alignment = _PRECISE_ALIGNMENT if precise else _ALIGNMENT
    boundary_room = _MIB - (offset % _MIB)
    allowed = min(max_bytes, boundary_room)
    if allowed < alignment:
        return None
    if precise:
        return (allowed // alignment) * alignment
    # Non-precise limits must divide 1 MiB, i.e. be a power of two >= 4096.
    return 1 << (allowed.bit_length() - 1)


def _resolve_precise_mode(start_offset: int, precise: bool, part_size: int) -> bool:
    """Auto-enable precise mode when offsets or part sizes need 1 KiB granularity.

    Without ``precise``, ``upload.getFile`` requires 4 KiB-aligned offsets and limits. Precise mode accepts 1 KiB alignment. This helper rejects offsets that are not multiples of 1 KiB.

    Args:
        start_offset: Initial download offset to align against protocol requirements.
        precise: Caller-requested precise-mode setting.
        part_size: Initial requested part size used to infer required granularity.
    """
    if start_offset % _PRECISE_ALIGNMENT != 0:
        raise ValueError(
            f"download offset {start_offset} must be a multiple of 1024 bytes; "
            "truncate resumed files to a 1 KiB boundary"
        )
    if not precise and (start_offset % _ALIGNMENT != 0 or part_size % _ALIGNMENT != 0):
        record_metric("media.download.precise_auto_enabled", 1)
        return True
    return precise


def _is_full_file_download(offset: int, limit: int | None, total_size: int | None) -> bool:
    """Report whether a request is open-ended or reaches the known file end.

    Args:
        offset: Requested range start.
        limit: Requested byte count or ``None`` for stream-to-EOF.
        total_size: Known full media size, if available.
    """
    if limit is None:
        return True
    return total_size is not None and offset + limit >= total_size


class _TransferWindow:
    """Slot/byte budget for in-flight download requests.

    A part sleeping through ``FLOOD_WAIT`` keeps its local slot and wire-byte charge. Reusing that slot would send new requests during the server's pacing interval. Other admitted parts continue.
    """

    def __init__(self, max_bytes: int) -> None:
        """Initialize a slot budget that admits an oversized first request.

        Args:
            max_bytes: Nominal in-flight byte capacity, coerced to at least one byte.
        """
        self.max_bytes = max(1, max_bytes)
        self.in_flight_bytes = 0

    def _has_room(self, nbytes: int) -> bool:
        """Check whether the next request can enter the byte window.

        Args:
            nbytes: Requested wire bytes to reserve.
        """
        return self.in_flight_bytes == 0 or self.in_flight_bytes + nbytes <= self.max_bytes

    def try_acquire(self, nbytes: int) -> bool:
        """Reserve bytes and a request slot when capacity is currently available.

        Args:
            nbytes: Requested wire bytes to reserve.
        """
        if not self._has_room(nbytes):
            return False
        self.in_flight_bytes += nbytes
        return True

    def release(self, nbytes: int) -> None:
        """Return a completed request's byte reservation.

        Args:
            nbytes: Wire-byte charge recorded when the request was admitted.
        """
        self.in_flight_bytes = max(0, self.in_flight_bytes - nbytes)


class _DownloadLaunchPacer:
    """Pace request launches after floods within the current concurrency limit."""

    def __init__(self, *, concurrency: int, clock: Clock = time.monotonic, sleep: SleepFunc = asyncio.sleep) -> None:
        """Initialize launch-rate state using injectable time and sleep functions.

        Args:
            concurrency: Fixed request-slot count used for conservative pacing estimates.
            clock: Monotonic time source returning seconds.
            sleep: Awaitable sleep implementation receiving seconds.
        """
        self._concurrency = max(1, concurrency)
        self._clock = clock
        self._sleep = sleep
        self._success_times: deque[float] = deque(maxlen=64)
        self._min_interval = 0.0
        self._next_launch_at = 0.0
        self._clean_successes = 0

    async def wait(self) -> None:
        """Reserve a launch time when the server has signaled a flood wait."""
        if self._min_interval > 0:
            now = self._clock()
            launch_at = max(self._next_launch_at, now)
            self._next_launch_at = launch_at + self._min_interval
            wait_s = launch_at - now
            if wait_s > 0:
                record_metric("media.download.launch_pace_wait_seconds", wait_s, unit="s")
                await self._sleep(wait_s)

    def on_success(self) -> None:
        """Gradually relax additional pacing after sufficient clean request completions."""
        self._success_times.append(self._clock())
        if self._min_interval <= 0:
            return
        self._clean_successes += 1
        if self._clean_successes < max(4, self._concurrency * 2):
            return
        self._clean_successes = 0
        self._min_interval *= 0.9
        if self._min_interval < _STAGGER_FLOOR:
            self._min_interval = 0.0
        if self._min_interval > 0:
            record_metric("media.download.launch_pace_rate", 1.0 / self._min_interval)

    def on_flood(self, exc: FloodWait) -> None:
        """Tighten launch pacing after server-side rate limiting.

        Args:
            exc: Server flood-wait signal used only to classify pacing telemetry.
        """
        self._clean_successes = 0
        target_rate = self._target_rate()
        interval = 1.0 / target_rate
        if self._min_interval > 0:
            interval = max(interval, self._min_interval * 1.25)
        self._min_interval = min(_MAX_LAUNCH_PACE_INTERVAL_S, interval)
        self._next_launch_at = max(self._next_launch_at, self._clock() + self._min_interval)
        record_metric(
            "media.download.launch_pace_rate", 1.0 / self._min_interval, attributes={"reason": type(exc).__name__}
        )

    def reset(self) -> None:
        """Remove flood pacing when throttling falls back to a single slot."""
        self._min_interval = 0.0
        self._next_launch_at = 0.0
        self._clean_successes = 0

    @property
    def current_rate_per_s(self) -> float:
        """Return the currently enforced maximum launch rate or zero when unpaced."""
        if self._min_interval <= 0:
            return 0.0
        return 1.0 / self._min_interval

    def _target_rate(self) -> float:
        """Estimate a conservative launch rate from the recent success window."""
        now = self._clock()
        while self._success_times and now - self._success_times[0] > 10.0:
            self._success_times.popleft()
        if len(self._success_times) >= 2:
            span = max(now - self._success_times[0], 1e-9)
            return max(1.0, len(self._success_times) / span * 0.9)
        return max(1.0, float(self._concurrency))


class _ProgressReporter:
    """Coalesce progress callbacks using configurable interval and part thresholds.

    Report the first update, then wait 250 ms or eight completed parts between callbacks by default. ``finish()`` emits a final value if needed.
    """

    def __init__(
        self,
        progress: ProgressCallback | None,
        total: int | None,
        *,
        min_interval: float = _PROGRESS_MIN_INTERVAL,
        max_parts: int = _PROGRESS_MAX_PARTS,
        clock: Clock = time.monotonic,
    ) -> None:
        """Store callback coalescing policy and the transfer total for later reports.

        Args:
            progress: Optional callback receiving committed byte counts and total bytes.
            total: Known total byte count or ``None`` for unknown stream length.
            min_interval: Minimum seconds between ordinary reports, defaults to 250 ms.
            max_parts: Completed-parts threshold that bypasses the time interval, defaults to eight.
            clock: Monotonic seconds source used to coalesce callbacks.
        """
        self._progress = progress
        self._total = total
        self._min_interval = min_interval
        self._max_parts = max_parts
        self._clock = clock
        self._last_time = float("-inf")
        self._parts_since_report = 0
        self._last_reported: int | None = None

    async def report(self, current: int) -> None:
        """Deliver progress only when the time or completed-part threshold is met.

        Args:
            current: Byte count committed/yielded since this operation's initial offset.
        """
        if self._progress is None:
            return
        self._parts_since_report += 1
        now = self._clock()
        if now - self._last_time < self._min_interval and self._parts_since_report < self._max_parts:
            return
        self._last_time = now
        self._parts_since_report = 0
        self._last_reported = current
        await _call_progress(self._progress, current, self._total)

    async def finish(self, current: int) -> None:
        """Deliver the final progress value if it has not already been reported.

        Args:
            current: Final byte count in the same units and origin as :meth:`report`.
        """
        if self._progress is None or self._last_reported == current:
            return
        self._last_reported = current
        await _call_progress(self._progress, current, self._total)


async def iter_download(
    invoke: RawInvoker,
    location: object,
    *,
    offset: int = 0,
    limit: int | None = None,
    part_size: int = DEFAULT_DOWNLOAD_PART_SIZE,
    progress: ProgressCallback | None = None,
    precise: bool = False,
    cdn_supported: bool = True,
    total_size: int | None = None,
    request_timeout: float | None = None,
    max_retries: int = 2,
    flood_sleep_threshold: int | None = 30,
    max_buffer_size: int | None = None,
    concurrency: int = DEFAULT_DOWNLOAD_CONCURRENCY,
    adaptive_concurrency: bool = True,
    launch_stagger: bool = True,
    max_in_flight_bytes: int | None = None,
    adaptive_part_size: bool = True,
    max_part_size: int = MAX_DOWNLOAD_CHUNK_SIZE,
    range_cache: DownloadRangeCache | bool | None = None,
    range_cache_key: str | None = None,
    range_cache_max_bytes: int = DEFAULT_RANGE_CACHE_BYTES,
    read_ahead_bytes: int = 0,
    verify_plain_hashes: bool = False,
    file_reference_refresher: FileReferenceRefresher | None = None,
) -> AsyncGenerator[bytes]:
    """Stream a media range in order through a bounded window of part requests.

    Args:
        invoke: Async raw-RPC invoker used for Telegram file requests.
        location: Telegram input file location to retrieve. An ``InputWebFileLocation`` requires an invoker routed to Telegram's configured webfile DC and does not support plain hash verification.
        offset: Starting byte offset, a multiple of 1 KiB, defaults to ``0``.
        limit: Exact byte count to yield. ``None`` uses ``total_size - offset`` when known, otherwise streams until EOF.
        part_size: Initial request size from 1 KiB through one MiB, defaults to 512 KiB. Explicit precise mode accepts any whole KiB, otherwise use powers of two.
        progress: Optional synchronous or async ``(current, total)`` callback. ``current`` counts yielded bytes from this invocation, ``total`` is the effective finite range length or ``None`` for unknown EOF.
        precise: Request Telegram's 1 KiB precise mode, enabled automatically for offsets or parts that need it.
        cdn_supported: Allow CDN redirects when the invoker supports dedicated CDN routing, defaults to ``True``. CDN hash verification is mandatory.
        total_size: Known full size, used for exact range completion and concurrency.
        request_timeout: Optional timeout in seconds passed to each raw request.
        max_retries: Non-flood transient retry budget per part, defaults to two.
        flood_sleep_threshold: Maximum retryable server flood wait in seconds, defaults to 30, ``None`` disables flood retries. Eligible waits retain their local slot and use a separate 16-retry cap per part.
        max_buffer_size: Legacy byte window alias used when ``max_in_flight_bytes`` is absent.
        concurrency: Maximum active part requests for a finite range, defaults to six. Unknown-length streams use one request at a time.
        adaptive_concurrency: Reduce new request slots on disconnects/timeouts, recover after clean completions, or keep one slot for the rest of the transfer after a premium flood wait.
        launch_stagger: Pace new launches after a flood wait, defaults to ``True``.
        max_in_flight_bytes: Local wire-byte window for parts until the consumer resumes after each yield. Defaults to 8 MiB, increased to ``part_size * concurrency`` for a larger finite-range window.
        adaptive_part_size: Probe larger legal parts for transfers of at least 8 MiB or unknown size.
        max_part_size: Largest legal adaptive part size, at most one MiB.
        range_cache: Borrowed cache instance or False to disable caching. Raw callers must supply an instance for caching and read-ahead. Client methods can use True to select a login-scoped cache.
        range_cache_key: Stable media identity required for caching and read-ahead, this raw-location API does not infer it.
        range_cache_max_bytes: Capacity for implicit caches owned by the connected client.
        read_ahead_bytes: Speculative cache-fill distance ahead of the consumer. Disabled for open-ended requests or finite ranges reaching the known EOF.
        verify_plain_hashes: Validate non-CDN chunks against complete Telegram hash intervals, fetching any missing bytes before yielding the requested slice.
        file_reference_refresher: Optional sync/async callback to renew an expired file reference once per part. The returned location must preserve its concrete type and every field except ``file_reference``.

    Yields:
        Contiguous ``bytes`` in increasing offset order. Progress advances when the consumer resumes after a yield. :func:`download_file` reports acknowledged writes and includes any retained resume prefix.

    Resource Lifetime:
        Close an iterator with ``await iterator.aclose()`` when stopping early. Closure cancels and joins its own part tasks. Shared cache producers and prefetch tasks remain cache-owned until completion or ``clear()``.
        The local byte window excludes cached payloads, background prefetch, extra CDN/plain-hash verification requests and any output the consumer retains.
        An ``InputGroupCallStream`` retrieves one segment in a 1 MiB request, with 100 ms readiness retries. Callers must already have joined the call and route to its stream DC.

    Raises:
        ValueError: A range, alignment, part size, retry or cache option is invalid.
        TypeError: ``verify_plain_hashes`` or ``launch_stagger`` is not boolean.
        MediaDownloadError: Telegram ends a finite requested interval before full coverage.
        MediaIntegrityError: Optional plain-file verification finds missing or mismatched hashes.
        CdnIntegrityError: CDN hash coverage or digest verification fails.
        asyncio.CancelledError: Iteration or an awaiting caller is cancelled.
    """

    _validate_download_options(
        offset,
        limit,
        part_size,
        max_retries,
        flood_sleep_threshold,
        max_buffer_size,
        concurrency,
        max_in_flight_bytes,
        adaptive_part_size,
        max_part_size,
        range_cache_max_bytes,
        read_ahead_bytes,
        precise,
    )
    if not isinstance(verify_plain_hashes, bool):
        raise TypeError("verify_plain_hashes must be a bool")
    if not isinstance(launch_stagger, bool):
        raise TypeError("launch_stagger must be a bool")
    if limit is None and total_size is not None:
        limit = max(0, total_size - offset)
    if read_ahead_bytes > 0 and _is_full_file_download(offset, limit, total_size):
        record_metric("media.download.read_ahead_disabled", 1)
        read_ahead_bytes = 0
    resolved_range_cache = _resolve_range_cache(
        invoke, range_cache, max_bytes=range_cache_max_bytes, read_ahead_bytes=read_ahead_bytes
    )
    effective_max_in_flight_bytes = max_in_flight_bytes if max_in_flight_bytes is not None else max_buffer_size
    location_state = _DownloadLocationState(location, total_size=total_size, verify_plain_hashes=verify_plain_hashes)
    reference_deduper = _FileReferenceRefreshDeduper()
    parts = _iter_download_parts(
        invoke,
        location_state=location_state,
        offset=offset,
        limit=limit,
        part_size=part_size,
        progress=progress,
        precise=precise,
        cdn_supported=cdn_supported,
        total_size=total_size,
        request_timeout=request_timeout,
        max_retries=max_retries,
        flood_sleep_threshold=flood_sleep_threshold,
        concurrency=concurrency,
        adaptive_concurrency=adaptive_concurrency,
        launch_stagger=launch_stagger,
        max_in_flight_bytes=effective_max_in_flight_bytes,
        adaptive_part_size=adaptive_part_size,
        max_part_size=max_part_size,
        range_cache=resolved_range_cache,
        range_cache_key=range_cache_key,
        read_ahead_bytes=read_ahead_bytes,
        verify_plain_hashes=verify_plain_hashes,
        reference_deduper=reference_deduper,
        file_reference_refresher=file_reference_refresher,
    )
    try:
        async for _offset, payload in parts:
            yield payload
            del payload
    finally:
        await parts.aclose()


async def _download_stream_segment(
    invoke: RawInvoker,
    location: types.InputGroupCallStream,
    *,
    request_timeout: float | None,
    max_retries: int,
    flood_sleep_threshold: int | None,
) -> bytes:
    """Fetch one already-joined live stream segment, leaving rejoin and resync to the caller.

    Args:
        invoke: Invoker routed to ``groupCall.stream_dc_id``.
        location: Timestamped audio or video segment, selected by the caller.
        request_timeout: Optional per-request timeout in seconds.
        max_retries: Retry budget for ``TIME_TOO_BIG`` readiness responses.
        flood_sleep_threshold: Whether pacing is enabled. Telegram specifies a fixed 100 ms delay for this location.
    """
    if not 0 <= location.scale <= 9:
        raise ValueError("group-call scale must describe a nonzero segment duration")
    if (location.video_channel is None) != (location.video_quality is None) or (
        location.video_quality is not None and location.video_quality not in (0, 1, 2)
    ):
        raise ValueError("group-call video requires both a channel and a quality from 0 to 2")
    request = functions.UploadGetFile(location=location, precise=False, cdn_supported=False, offset=0, limit=_MIB)
    readiness_retries = 0
    flood_retries = 0
    while True:
        record_metric("media.download.part_requests", 1)
        try:
            response = await invoke(request, request_timeout=request_timeout, retry=False, flood_sleep_threshold=0)
        except RpcError as exc:
            if isinstance(exc, FloodWait) and not isinstance(exc, TransportFlood):
                if not flood_sleep_threshold or flood_retries >= MAX_FLOOD_RETRIES_PER_PART:
                    raise
                flood_retries += 1
            elif exc.rpc_error_name == "TIME_TOO_BIG" and readiness_retries < max_retries:
                readiness_retries += 1
            else:
                raise
            record_metric("media.download.stream_readiness_retries", 1)
            await asyncio.sleep(0.1)
            continue
        if not isinstance(response, types.UploadFile) or len(response.bytes) > _MIB:
            raise MediaDownloadError("unexpected group-call segment response, resynchronize the stream")
        return response.bytes


async def _iter_download_parts(
    invoke: RawInvoker,
    *,
    location_state: _DownloadLocationState,
    offset: int,
    limit: int | None,
    part_size: int,
    progress: ProgressCallback | None,
    precise: bool,
    cdn_supported: bool,
    total_size: int | None,
    request_timeout: float | None,
    max_retries: int,
    flood_sleep_threshold: int | None,
    concurrency: int,
    adaptive_concurrency: bool,
    launch_stagger: bool,
    max_in_flight_bytes: int | None,
    adaptive_part_size: bool,
    max_part_size: int,
    range_cache: DownloadRangeCache | None,
    range_cache_key: str | None,
    read_ahead_bytes: int,
    verify_plain_hashes: bool,
    reference_deduper: _FileReferenceRefreshDeduper,
    file_reference_refresher: FileReferenceRefresher | None,
    ordered: bool = True,
) -> AsyncGenerator[tuple[int, bytes]]:
    """Fetch disjoint parts and yield their absolute offsets with the validated bytes.

    Args:
        invoke: Raw RPC invoker for file-part requests.
        location_state: Mutable raw-location holder supporting stale-reference refresh.
        offset: Initial requested byte offset.
        limit: Exact remaining range length or ``None`` for stream-to-EOF.
        part_size: Initial legal request size in bytes.
        progress: Optional callback receiving yielded byte counts and total bytes.
        precise: Whether requests use 1 KiB precise protocol alignment.
        cdn_supported: Whether file requests can be redirected to the CDN.
        total_size: Known complete file size used for finite planning and prefetch bounds.
        request_timeout: Optional raw-RPC timeout in seconds.
        max_retries: Non-flood transient retry allowance per part.
        flood_sleep_threshold: Largest retryable server flood wait in seconds.
        concurrency: Maximum simultaneous requested parts for finite ranges.
        adaptive_concurrency: Whether connection health signals lower active slots.
        launch_stagger: Whether flood-recovery launch pacing is enabled.
        max_in_flight_bytes: Local wire-byte window for scheduled parts, excluding prefetch and extra verification requests.
        adaptive_part_size: Whether large transfers may probe larger legal part sizes.
        max_part_size: Maximum adaptive request size in bytes.
        range_cache: Optional cache used to deduplicate exact requested ranges.
        range_cache_key: Stable cache identity, required to use ``range_cache``.
        read_ahead_bytes: Best-effort speculative cache-fill budget in bytes.
        verify_plain_hashes: Whether non-CDN responses require Telegram file-hash validation.
        reference_deduper: Shared coordinator for concurrent stale-reference refreshes.
        file_reference_refresher: Optional callback supplying a renewed raw location.
        ordered: Hold late parts until their predecessors arrive unless writing a finite private staging file.
    """
    if limit == 0:
        await _call_progress(progress, 0, 0)
        return
    if isinstance(location_state.current, types.InputGroupCallStream):
        if (max_in_flight_bytes is not None and max_in_flight_bytes < _MIB) or max_part_size < _MIB:
            raise ValueError("group-call segments require a 1 MiB request window")
        if verify_plain_hashes:
            raise ValueError("live group-call segments do not provide static file hashes")
        if offset >= _MIB or (limit is not None and offset + limit > _MIB):
            raise ValueError("requested range exceeds one group-call segment")
        segment = await _download_stream_segment(
            invoke,
            location_state.current,
            request_timeout=request_timeout,
            max_retries=max_retries,
            flood_sleep_threshold=flood_sleep_threshold,
        )
        if limit is not None and offset + limit > len(segment):
            raise MediaDownloadError("group-call segment ended before the requested range")
        payload = segment[offset : None if limit is None else offset + limit]
        if payload:
            yield offset, payload
        await _call_progress(progress, len(payload), limit)
        return
    end_offset = None if limit is None else offset + limit
    location_state.end_offset = end_offset
    next_request_offset = offset
    effective_precise = _resolve_precise_mode(offset, precise, part_size)
    effective_concurrency = concurrency if end_offset is not None else 1
    byte_window = max_in_flight_bytes or max(DEFAULT_DOWNLOAD_IN_FLIGHT_BYTES, part_size * effective_concurrency)
    window = _TransferWindow(byte_window)
    pending: set[_PartTask] = set()
    completed: asyncio.Queue[_PartTask] = asyncio.Queue()
    ready: dict[int, _ReadyPart] = {}
    reporter = _ProgressReporter(progress, limit if limit is not None else total_size) if progress is not None else None
    launch_pacer = (
        _DownloadLaunchPacer(concurrency=effective_concurrency)
        if launch_stagger and effective_concurrency > 1
        else None
    )
    throttle = (
        _AdaptiveDownloadThrottle(effective_concurrency) if adaptive_concurrency and effective_concurrency > 1 else None
    )
    part_sizer = _AdaptivePartSizer(
        initial_size=part_size,
        max_size=max_part_size,
        total_bytes=limit if limit is not None else total_size,
        enabled=adaptive_part_size,
    )
    plain_verifier = (
        _PlainFileHashVerifier(
            invoke,
            location_state=location_state,
            precise=effective_precise,
            cdn_supported=cdn_supported,
            request_timeout=request_timeout,
            max_retries=max_retries,
            flood_sleep_threshold=flood_sleep_threshold,
            reference_deduper=reference_deduper,
            file_reference_refresher=file_reference_refresher,
            max_cached_bytes=byte_window,
        )
        if verify_plain_hashes
        else None
    )
    downloaded = 0
    exhausted = False

    async def on_part_retry(exc: Exception, attempt: int) -> None:
        """Feed retry outcomes into adaptive concurrency and launch pacing controls.

        Args:
            exc: Retryable transport or flood exception just observed.
            attempt: One-based applicable retry/flood attempt number for this part.
        """
        if throttle is not None:
            await throttle.on_retry(exc, attempt)
            if launch_pacer is not None and throttle.limit <= 1:
                launch_pacer.reset()
        if launch_pacer is not None and isinstance(exc, FloodWait) and (throttle is None or throttle.limit > 1):
            launch_pacer.on_flood(exc)

    cache_identity: str | bytes | None = range_cache_key
    if type(range_cache) is DownloadRangeCache and range_cache_key is not None:
        # Keep custom cache hooks intact while hashing the built-in cache identity only once per transfer
        cache_identity = range_cache._digest(range_cache_key)
    inline_hits = 0

    async def request_part(request_offset: int, wire_limit: int) -> bytes:
        """Retrieve and verify one range using the shared transfer settings.

        Args:
            request_offset: Starting byte offset of the scheduled wire request.
            wire_limit: Protocol-legal request length and byte-window charge.
        """
        return await _download_part_with_reference_refresh(
            invoke,
            location_state=location_state,
            offset=request_offset,
            limit=wire_limit,
            precise=effective_precise,
            cdn_supported=cdn_supported,
            request_timeout=request_timeout,
            max_retries=max_retries,
            flood_sleep_threshold=flood_sleep_threshold,
            retry_observer=on_part_retry,
            reference_deduper=reference_deduper,
            file_reference_refresher=file_reference_refresher,
            plain_verifier=plain_verifier,
        )

    def validate(
        request_offset: int, wire_limit: int, expect_limit: int, payload: bytes, started: float | None
    ) -> _ReadyPart:
        """Normalize the response and record adaptation samples before publication.

        Args:
            request_offset: Starting byte offset of the scheduled wire request.
            wire_limit: Protocol-legal request length and byte-window charge.
            expect_limit: Exact bytes required after tail trimming.
            payload: Received or cached range.
            started: Monotonic sample start while part-size probing is active.
        """
        received = len(payload)
        short_read = received < wire_limit
        if end_offset is not None:
            if received == 0 and expect_limit > 0 and effective_concurrency <= 1:
                raise MediaDownloadError(
                    f"download returned empty payload with {end_offset - request_offset} bytes remaining"
                )
            payload = _validate_concurrent_payload(
                request_offset, payload, expect_limit=expect_limit, target_end=end_offset
            )
        elif len(payload) > expect_limit:
            payload = payload[:expect_limit]
        if throttle is not None:
            throttle.on_success()
        if launch_pacer is not None:
            launch_pacer.on_success()
        if started is not None:
            part_sizer.on_success(
                requested_size=wire_limit, received_size=received, duration_s=max(time.perf_counter() - started, 1e-9)
            )
        return payload, wire_limit, short_read

    async def fetch(request_offset: int, wire_limit: int, expect_limit: int) -> tuple[int, _ReadyPart]:
        """Fetch one scheduled range, including any required pacing and cache coordination.

        Args:
            request_offset: Starting byte offset of the scheduled wire request.
            wire_limit: Protocol-legal request length and byte-window charge.
            expect_limit: Exact bytes required for the finite target after tail trimming.
        """
        if launch_pacer is not None and (throttle is None or throttle.limit > 1):
            await launch_pacer.wait()
        started = time.perf_counter() if not part_sizer._settled else None
        if range_cache is None or cache_identity is None:
            payload = await request_part(request_offset, wire_limit)
        else:
            payload = await _download_part_cached(
                request_part, range_cache, cache_identity, request_offset, wire_limit, location_state, plain_verifier
            )
        return request_offset, validate(request_offset, wire_limit, expect_limit, payload, started)

    def fill_window() -> None:
        """Launch legal parts until a slot, byte or target boundary prevents more work."""
        nonlocal next_request_offset, inline_hits
        while not exhausted and (end_offset is None or next_request_offset < end_offset):
            allowed = effective_concurrency if throttle is None else min(effective_concurrency, throttle.limit)
            # Keep refilling behind a slow predecessor, count ready parts when they can already be drained
            blocked = ordered and offset + downloaded not in ready
            if len(pending) + (0 if blocked else len(ready)) >= allowed:
                return
            remaining = part_sizer.current_size if end_offset is None else end_offset - next_request_offset
            aligned_remaining = (
                (remaining + 1023) // 1024 * 1024 if effective_precise else 1 << (remaining - 1).bit_length()
            )
            target = min(part_sizer.current_size, window.max_bytes, aligned_remaining)
            wire_limit = _legal_request_limit(next_request_offset, target, precise=effective_precise)
            if wire_limit is None:
                wire_limit = _PRECISE_ALIGNMENT if effective_precise else _ALIGNMENT
            expect_limit = wire_limit if end_offset is None else min(wire_limit, end_offset - next_request_offset)
            if not window.try_acquire(wire_limit):
                record_metric("media.download.byte_window_waits", 1)
                return
            request_offset = next_request_offset
            record_metric("media.download.in_flight_bytes", window.in_flight_bytes, unit="bytes")
            next_request_offset += expect_limit
            if (
                range_cache is not None
                and isinstance(cache_identity, bytes)
                and plain_verifier is None
                and inline_hits < _MAX_INLINE_CACHE_HITS
                and (launch_pacer is None or not launch_pacer.current_rate_per_s)
                and not range_cache._lock.locked()
            ):
                started = time.perf_counter() if not part_sizer._settled else None
                cached = range_cache._cached((cache_identity, request_offset, wire_limit))
                if cached is not None and (end_offset is not None or len(cached) >= wire_limit):
                    ready[request_offset] = validate(request_offset, wire_limit, expect_limit, cached, started)
                    inline_hits += 1
                    continue
            task = asyncio.create_task(fetch(request_offset, wire_limit, expect_limit))
            pending.add(task)
            task.add_done_callback(completed.put_nowait)

    try:
        fill_window()
        while pending or ready:
            if inline_hits >= _MAX_INLINE_CACHE_HITS:
                # A warm cache can serve the entire transfer without any other suspension point
                inline_hits = 0
                await asyncio.sleep(0)
            part_offset = offset + downloaded if ordered or not ready else next(iter(ready))
            current = ready.pop(part_offset, None)
            if current is not None:
                payload, charge, short_read = current
                del current
                if not payload:
                    window.release(charge)
                    exhausted = True
                    break
                try:
                    yield part_offset, payload
                finally:
                    window.release(charge)
                consumed = len(payload)
                del payload
                downloaded += consumed
                if reporter is not None:
                    await reporter.report(downloaded)
                if read_ahead_bytes:
                    _prefetch_read_ahead(
                        invoke,
                        location_state=location_state,
                        precise=effective_precise,
                        cdn_supported=cdn_supported,
                        request_timeout=request_timeout,
                        max_retries=max_retries,
                        flood_sleep_threshold=flood_sleep_threshold,
                        range_cache=range_cache,
                        range_cache_key=cache_identity,
                        start_offset=part_offset + consumed,
                        part_size=part_sizer.current_size,
                        read_ahead_bytes=read_ahead_bytes,
                        hard_end=total_size,
                        reference_deduper=reference_deduper,
                        file_reference_refresher=file_reference_refresher,
                        plain_verifier=plain_verifier,
                    )
                if short_read or (end_offset is None and part_offset + consumed == location_state.web_file_size):
                    exhausted = True
                fill_window()
                continue
            if not pending:
                break
            # Register each task once and drop completed tasks before launching their replacements
            task = await completed.get()
            while True:
                pending.remove(task)
                request_offset, ready_part = task.result()
                ready[request_offset] = ready_part
                del task, ready_part
                if completed.empty():
                    break
                task = completed.get_nowait()
            if end_offset is not None:
                fill_window()
        # The planner assigns each disjoint interval once and fetch validates its exact size
        if end_offset is not None and (next_request_offset != end_offset or downloaded != limit):
            raise MediaDownloadError(
                f"incomplete streamed download coverage for [{offset}, {end_offset}), delivered {downloaded} bytes"
            )
        if reporter is not None:
            await reporter.finish(downloaded)
    except GeneratorExit:
        raise
    except BaseException:
        # Preserve the original failure while part finalizers settle through further cancellation
        with suppress(asyncio.CancelledError):
            await _cancel_tasks(pending)
        raise
    finally:
        await _cancel_tasks(pending)


async def download_file(
    invoke: RawInvoker,
    location: object,
    destination: Destination = None,
    *,
    offset: int = 0,
    limit: int | None = None,
    part_size: int = DEFAULT_DOWNLOAD_PART_SIZE,
    resume: bool = False,
    progress: ProgressCallback | None = None,
    precise: bool = False,
    cdn_supported: bool = True,
    total_size: int | None = None,
    request_timeout: float | None = None,
    max_retries: int = 2,
    flood_sleep_threshold: int | None = 30,
    max_buffer_size: int | None = None,
    concurrency: int = DEFAULT_DOWNLOAD_CONCURRENCY,
    adaptive_concurrency: bool = True,
    launch_stagger: bool = True,
    max_in_flight_bytes: int | None = None,
    adaptive_part_size: bool = True,
    max_part_size: int = MAX_DOWNLOAD_CHUNK_SIZE,
    range_cache: DownloadRangeCache | bool | None = None,
    range_cache_key: str | None = None,
    range_cache_max_bytes: int = DEFAULT_RANGE_CACHE_BYTES,
    read_ahead_bytes: int = 0,
    verify_plain_hashes: bool = False,
    file_reference_refresher: FileReferenceRefresher | None = None,
) -> MediaDownloadResult:
    """Download media into memory, a path or a caller-owned binary stream.

    Args:
        invoke: Async raw-RPC invoker used for Telegram file requests.
        location: Telegram input file location to retrieve. An ``InputWebFileLocation`` requires an invoker routed to Telegram's configured webfile DC and does not support plain hash verification.
        destination: ``None`` for in-memory bytes, a path to create/overwrite or an open binary stream written from its current position.
        offset: Starting byte offset, a multiple of 1 KiB, defaults to ``0``.
        limit: Exact requested byte count or ``None`` to continue until EOF.
        part_size: Initial request size from 1 KiB through one MiB, defaults to 512 KiB. Explicit precise mode accepts any whole KiB, otherwise use powers of two.
        resume: Retain an existing path's 1 KiB-aligned prefix and fetch from ``offset`` plus that length, defaults to ``False``. It does not verify the retained prefix.
        progress: Optional synchronous or async ``(current, total)`` callback. ``current`` counts acknowledged operation bytes including a retained resume prefix, ``total`` is the effective ``limit`` or otherwise ``total_size``.
        precise: Request Telegram's 1 KiB precise mode, enabled automatically when required.
        cdn_supported: Permit CDN redirects and their mandatory block verification when the invoker supports dedicated CDN routing.
        total_size: Known full file size used to preserve finite concurrent coverage.
        request_timeout: Optional timeout in seconds passed to each raw request.
        max_retries: Non-flood transient retry budget per part, defaults to two.
        flood_sleep_threshold: Maximum retryable server flood wait in seconds, defaults to 30, ``None`` disables flood retries. Eligible waits retain their local slot and use a separate 16-retry cap per part.
        max_buffer_size: Legacy byte window alias used when ``max_in_flight_bytes`` is absent.
        concurrency: Maximum active part requests for finite ranges and queued destination writes, defaults to six. Unknown-length transfers use one part request at a time.
        adaptive_concurrency: Reduce new request slots on disconnects/timeouts, recover after clean completions, or keep one slot after a premium flood wait.
        launch_stagger: Pace new request launches after a flood wait.
        max_in_flight_bytes: Local wire-byte window for part requests, separate from the writer queue and retained output. Defaults to 8 MiB, increased to ``part_size * concurrency`` for a larger finite-range window.
        adaptive_part_size: Probe larger legal parts for transfers of at least 8 MiB or unknown size.
        max_part_size: Upper bound for adaptive parts, no greater than one MiB.
        range_cache: Borrowed cache instance or False to disable caching. Raw callers must supply an instance for caching and read-ahead. Client methods can use True to select a login-scoped cache.
        range_cache_key: Stable media identity required for caching and read-ahead, this raw-location API does not infer it.
        range_cache_max_bytes: Capacity for implicit caches owned by the connected client.
        read_ahead_bytes: Speculative cache-fill distance ahead of consumed parts. Disabled for open-ended requests or finite ranges reaching the known EOF.
        verify_plain_hashes: Verify non-CDN data against complete SHA-256 hash intervals, fetching missing interval bytes before writing the requested slice. Retained resume bytes are not checked.
        file_reference_refresher: Optional sync/async callback for one stale-reference refresh per part. The returned location must preserve its concrete type and every field except ``file_reference``.

    Returns:
        Metadata including the output path or stream. With ``destination=None``, ``data`` contains the downloaded bytes and ``destination`` holds the internal ``BytesIO``. Caller-provided streams remain open.

    Destination Ownership and Rollback:
        ``None`` creates an internal ``BytesIO``. Paths create parent directories and publish non-resume downloads using a private sibling and atomic replacement. A symlink continues to point to its original target. Resume reuses the aligned prefix (or the entire requested range when already available). Failure discards unpublished staging files, restores the original contents of resumed files, clears internal buffers and restores caller ``BytesIO`` contents and position. Other caller streams remain open without rollback.
        Failure cleanup joins owned part and writer tasks before restoring the destination, including under repeated cancellation. Secondary progress, write acknowledgement or cleanup errors do not replace the original failure. Progress callbacks remain cancellable during error reporting. Filesystem restoration errors are logged. Borrowed range-cache work remains cache-owned. Payload/key buffers are not explicitly zeroized. The local byte window excludes the writer queue, cached payloads, prefetch and extra hash-verification requests.
        An ``InputGroupCallStream`` retrieves one segment in a 1 MiB request, with 100 ms readiness retries. Callers must already have joined the call and route to its stream DC.

    Raises:
        ValueError: An offset, limit, part/cache/window option is invalid.
        TypeError: ``verify_plain_hashes`` or ``launch_stagger`` is not boolean.
        MediaDownloadError: A response, finite range or destination write is invalid.
        MediaIntegrityError: Optional plain-file integrity verification fails.
        CdnIntegrityError: CDN hash coverage or digest verification fails.
        OSError: A path destination cannot be created, written, flushed or truncated.
        asyncio.CancelledError: The transfer is cancelled after owned work settles and destination cleanup is attempted.
    """
    _validate_download_options(
        offset,
        limit,
        part_size,
        max_retries,
        flood_sleep_threshold,
        max_buffer_size,
        concurrency,
        max_in_flight_bytes,
        adaptive_part_size,
        max_part_size,
        range_cache_max_bytes,
        read_ahead_bytes,
        precise,
    )
    if not isinstance(verify_plain_hashes, bool):
        raise TypeError("verify_plain_hashes must be a bool")
    if not isinstance(launch_stagger, bool):
        raise TypeError("launch_stagger must be a bool")
    if read_ahead_bytes > 0 and _is_full_file_download(offset, limit, total_size):
        record_metric("media.download.read_ahead_disabled", 1)
        emit_event(
            _LOGGER,
            logging.WARNING,
            "media.download.read_ahead",
            outcome="disabled",
            reason="full_file_download",
            read_ahead_bytes=read_ahead_bytes,
        )
        read_ahead_bytes = 0
    resolved_range_cache = _resolve_range_cache(
        invoke, range_cache, max_bytes=range_cache_max_bytes, read_ahead_bytes=read_ahead_bytes
    )
    effective_max_in_flight_bytes = max_in_flight_bytes if max_in_flight_bytes is not None else max_buffer_size
    location_state = _DownloadLocationState(location, total_size=total_size, verify_plain_hashes=verify_plain_hashes)
    reference_deduper = _FileReferenceRefreshDeduper()
    if limit is None and total_size is not None:
        limit = max(0, total_size - offset)
    if isinstance(destination, str | os.PathLike):
        destination_handle = await run_io(_open_destination, destination, resume=resume, on_cancel=_rollback_path)
    else:
        destination_handle = _open_destination(destination, resume=resume)
    original_existing = destination_handle.existing_bytes
    verified_existing = (
        limit
        if limit is not None and original_existing >= limit
        else original_existing - len(destination_handle.resume_tail)
    )
    remaining = None if limit is None else max(0, limit - verified_existing)
    current_offset = offset + verified_existing
    downloaded = verified_existing
    reporter = _ProgressReporter(progress, limit if limit is not None else total_size)
    writer: _ConcurrentDestinationWriter | None = None
    write_acks: deque[tuple[asyncio.Future[None], int]] = deque()

    async def report_committed(*, drain_all: bool = False) -> None:
        """Advance progress after completed writes, before the final flush.

        Args:
            drain_all: Await every queued acknowledgement instead of only completed heads.
        """
        nonlocal downloaded
        while write_acks and (drain_all or write_acks[0][0].done()):
            acknowledgement, payload_size = write_acks.popleft()
            await acknowledgement
            downloaded += payload_size
            if limit is None or downloaded < limit:
                await reporter.report(downloaded)

    started = time.perf_counter()
    try:
        positional = (
            destination_handle.temporary_path is not None
            and remaining is not None
            and concurrency > 1
            and not read_ahead_bytes
        )
        # A small backlog overlaps disk I/O without doubling the network window for large parts
        queue_size = min(concurrency, MAX_DOWNLOAD_CHUNK_SIZE // part_size) if positional else concurrency
        writer = _ConcurrentDestinationWriter(destination_handle, queue_size=queue_size, sequential=not positional)
        parts = _iter_download_parts(
            invoke,
            location_state=location_state,
            offset=current_offset,
            limit=remaining,
            part_size=part_size,
            progress=None,
            precise=precise,
            cdn_supported=cdn_supported,
            total_size=total_size,
            request_timeout=request_timeout,
            max_retries=max_retries,
            flood_sleep_threshold=flood_sleep_threshold,
            concurrency=concurrency,
            adaptive_concurrency=adaptive_concurrency,
            launch_stagger=launch_stagger,
            max_in_flight_bytes=effective_max_in_flight_bytes,
            adaptive_part_size=adaptive_part_size,
            max_part_size=max_part_size,
            range_cache=resolved_range_cache,
            range_cache_key=range_cache_key,
            read_ahead_bytes=read_ahead_bytes,
            verify_plain_hashes=verify_plain_hashes,
            reference_deduper=reference_deduper,
            file_reference_refresher=file_reference_refresher,
            ordered=not positional,
        )
        try:
            async for part_offset, payload in parts:
                acknowledgement = await writer.submit(part_offset - current_offset, payload, wait_for_completion=False)
                write_acks.append((acknowledgement, len(payload)))
                del payload
                await report_committed()
        except BaseException:
            with suppress(BaseException):
                await parts.aclose()
            raise
        else:
            await parts.aclose()
        stats = await writer.close()
        _record_writer_stats(stats)
        await report_committed(drain_all=True)
        await reporter.finish(downloaded)
        if destination_handle.should_close:

            def finish_path() -> None:
                """Publish a completed replacement or trim an already-complete resumed file."""
                if limit is not None and original_existing > limit:
                    destination_handle.handle.truncate(limit)
                if destination_handle.temporary_path is not None:
                    assert destination_handle.publication_path is not None
                    target = destination_handle.publication_path
                    # Check write access without truncating the old file, then copy its current access bits
                    try:
                        original_fd = os.open(target, os.O_WRONLY | getattr(os, "O_NONBLOCK", 0))
                    except FileNotFoundError:
                        pass
                    else:
                        try:
                            mode = os.fstat(original_fd).st_mode
                            if not stat.S_ISREG(mode):
                                raise MediaDownloadError("download path must refer to a regular file")
                            if os.name == "posix":
                                os.fchmod(destination_handle.handle.fileno(), mode & 0o777)
                        finally:
                            os.close(original_fd)
                    destination_handle.handle.close()
                    os.replace(destination_handle.temporary_path, target)
                else:
                    destination_handle.handle.close()

            await run_io(finish_path, finish_on_cancel=True)
        result = MediaDownloadResult(
            bytes_downloaded=downloaded,
            offset=offset,
            destination=destination_handle.path or destination_handle.handle,
            data=destination_handle.get_data(),
            raw_location=location_state.current,
        )
    except BaseException:
        # User callbacks remain cancellable, owned resource settlement survives repeated cancellation
        with suppress(BaseException):
            await report_committed()

        async def cleanup() -> None:
            """Settle owned writes and restore the destination under repeated cancellation."""
            try:
                if writer is not None:
                    await writer.abort()
            finally:
                try:
                    if write_acks:
                        await asyncio.gather(*(ack for ack, _size in write_acks), return_exceptions=True)
                finally:
                    await _cleanup_failed_destination(destination_handle)

        cleanup_task = asyncio.create_task(cleanup())
        while not cleanup_task.done():
            try:
                # Wait for completion without installing a shield callback that reports later cleanup errors
                await asyncio.wait((cleanup_task,))
            except asyncio.CancelledError:
                continue
        try:
            cleanup_task.result()
        except BaseException as cleanup_error:
            emit_event(
                _LOGGER,
                logging.ERROR,
                "media.download.cleanup_failed",
                outcome="error",
                error_type=type(cleanup_error).__name__,
            )
        duration_ms = (time.perf_counter() - started) * 1000
        record_metric("media.download.errors", 1, attributes={"concurrency": concurrency, "limit": limit})
        emit_event(
            _LOGGER,
            40,
            "media.download",
            outcome="error",
            offset=offset,
            limit=limit,
            part_size=part_size,
            concurrency=concurrency,
            duration_ms=duration_ms,
        )
        raise
    duration_ms = (time.perf_counter() - started) * 1000
    throughput_bytes_s = result.bytes_downloaded / max(duration_ms / 1000, 1e-9)
    record_metric(
        "media.download.bytes",
        result.bytes_downloaded,
        unit="bytes",
        attributes={"concurrency": concurrency, "limit": limit},
    )
    record_metric(
        "media.download.duration", duration_ms, unit="ms", attributes={"concurrency": concurrency, "limit": limit}
    )
    record_metric(
        "media.download.throughput",
        throughput_bytes_s,
        unit="bytes/s",
        attributes={"concurrency": concurrency, "limit": limit},
    )
    emit_event(
        _LOGGER,
        20,
        "media.download",
        outcome="success",
        bytes_downloaded=result.bytes_downloaded,
        offset=offset,
        limit=limit,
        part_size=part_size,
        concurrency=concurrency,
        duration_ms=duration_ms,
        throughput_bytes_s=throughput_bytes_s,
    )
    return result


def _resolve_media_download(
    media: object, destination: Destination, options: dict[str, Any]
) -> tuple[object, int | None]:
    """Resolve the actual request location, size and cache policy for a media wrapper.

    Args:
        media: Raw or normalized media source, local file ID or input location.
        destination: Explicit output destination, absent for playback in memory.
        options: Transfer options updated with the effective cache settings, extracting the total size.
    """
    if is_file_id(media):
        media = media_from_file_id(media)
    protected = _is_protected_media(media)
    if protected and destination is not None:
        raise MediaDownloadError("protected or self-destructing media cannot be saved")
    location = download_location_from_media(media)
    if protected:
        options.update(range_cache=False, range_cache_key=None, read_ahead_bytes=0)
    elif options.get("range_cache_key") is None and (options.get("range_cache") or options.get("read_ahead_bytes")):
        options["range_cache_key"] = try_encode_file_id(location)
    total_size = options.pop("total_size", None)
    if total_size is None:
        resolved = media_from_raw(media)
        if resolved is not None:
            total_size = resolved.size
    return location, total_size


async def iter_download_media(invoke: RawInvoker, media: object, **kwargs: Any) -> AsyncGenerator[bytes]:
    """Resolve a supported media object and stream it through :func:`iter_download`.

    Args:
        invoke: Async raw-RPC invoker used for file requests.
        media: A :class:`Media`, file ID, raw document, photo, message, story, web document or input file location. Protected sources bypass shared range caches.
        kwargs: Download options forwarded to :func:`iter_download`, missing cache keys and total sizes are inferred when possible.

    Yields:
        Ordered byte chunks with the caching, CDN and integrity checks of :func:`iter_download`. Closing this wrapper closes its nested iterator and joins transfer-owned tasks, borrowed cache work remains cache-owned.

    Raises:
        MediaDownloadError: ``media`` cannot be resolved to an input file location.
        asyncio.CancelledError: The active stream is cancelled, transfer-owned part tasks are cancelled and joined.
    """
    location, total_size = _resolve_media_download(media, None, kwargs)
    iterator = iter_download(invoke, location, total_size=total_size, **kwargs)
    try:
        async for payload in iterator:
            yield payload
            del payload
    finally:
        await iterator.aclose()


async def download_media(
    invoke: RawInvoker, media: object, destination: Destination = None, **kwargs: Any
) -> MediaDownloadResult:
    """Resolve media and materialize it through :func:`download_file`.

    Args:
        invoke: Async raw-RPC invoker used for file requests.
        media: A :class:`Media`, file ID, raw document, photo, message, story, web document or input file location. Protected sources support uncached in-memory playback only.
        destination: In-memory, path or binary-stream destination forwarded to :func:`download_file`.
        kwargs: Download options forwarded to :func:`download_file`, missing cache keys and total sizes are inferred when possible.

    Returns:
        The same result and destination-ownership semantics as :func:`download_file`.

    Raises:
        MediaDownloadError: The supplied media cannot produce a download location.
        MediaIntegrityError: Enabled plain-file verification fails.
        CdnIntegrityError: CDN hash coverage or digest verification fails.
        asyncio.CancelledError: The transfer is cancelled, with the cleanup conditions described by :func:`download_file`.
    """
    location, total_size = _resolve_media_download(media, destination, kwargs)
    return await download_file(invoke, location, destination, total_size=total_size, **kwargs)


def download_location_from_media(media: object) -> object:
    """Resolve a media model, raw Telegram object, file ID or input location for download.

    Args:
        media: Supported high-level, raw, encoded or already-resolved media input.

    Returns:
        An ``InputFileLocation`` for ``upload.getFile`` or an ``InputWebFileLocation`` for ``upload.getWebFile``. Remote URLs are never fetched directly.

    Raises:
        MediaDownloadError: The object has no download-capable document or photo location.
    """
    if is_file_id(media):
        return download_location_from_media(media_from_file_id(media))
    if isinstance(media, Media):
        if media.location is not None:
            return media.location
        if media.raw is not None:
            return download_location_from_media(media.raw)
    if _is_input_file_location(media) or _is_input_web_file_location(media):
        return media
    if isinstance(media, types.WebDocument):
        return types.InputWebFileLocation(url=media.url, access_hash=media.access_hash)
    if isinstance(media, Message | types.Message | types.StoryItem | types.UpdateShortSentMessage):
        return download_location_from_media(media.media)
    if isinstance(media, types.MessageMediaDocument) and media.document is not None:
        return download_location_from_media(media.document)
    if isinstance(media, types.Document):
        return types.InputDocumentFileLocation(
            id=media.id, access_hash=media.access_hash, file_reference=media.file_reference, thumb_size=""
        )
    if isinstance(media, types.MessageMediaPhoto) and media.photo is not None:
        return download_location_from_media(media.photo)
    if isinstance(media, types.Photo):
        _, thumb_size = largest_photo_size(media.sizes)
        if not thumb_size:
            raise MediaDownloadError("photo has no downloadable size")
        return types.InputPhotoFileLocation(
            id=media.id, access_hash=media.access_hash, file_reference=media.file_reference, thumb_size=thumb_size
        )
    raise MediaDownloadError(f"cannot resolve download location from {type(media).__name__}")


def media_from_raw(raw: object) -> Media | None:
    """Normalize supported raw Telegram media shapes into a :class:`Media` record.

    Args:
        raw: ``Media``, ``Message``, ``UpdateShortSentMessage``, ``StoryItem``, document/photo media, document, photo, web document or input location.

    Returns:
        A normalized media record or ``None`` when ``raw`` is unsupported or absent.
    """
    if isinstance(raw, Media):
        return raw
    if raw is None:
        return None
    if isinstance(raw, Message):
        return media_from_raw(raw.media)
    if isinstance(raw, types.Message | types.StoryItem | types.UpdateShortSentMessage):
        media = media_from_raw(raw.media)
        return replace(media, raw=raw) if media is not None else None
    if isinstance(raw, types.MessageMediaDocument) and isinstance(raw.document, types.Document):
        return _media_from_document(raw.document, raw=raw)
    if isinstance(raw, types.Document):
        return _media_from_document(raw, raw=raw)
    if isinstance(raw, types.MessageMediaPhoto) and isinstance(raw.photo, types.Photo):
        return _media_from_photo(raw.photo, raw=raw)
    if isinstance(raw, types.Photo):
        return _media_from_photo(raw, raw=raw)
    if isinstance(raw, types.WebDocument):
        return Media(
            id=0,
            mime_type=raw.mime_type,
            file_name=document_file_name(raw.attributes),
            size=raw.size,
            raw=raw,
            access_hash=raw.access_hash,
            location=download_location_from_media(raw),
        )
    if _is_input_file_location(raw) or _is_input_web_file_location(raw):
        return Media(id=0, raw=raw, location=raw)
    return None


class _DownloadLocationState:
    """Renew references concurrently while retaining the transfer's original file identity."""

    def __init__(self, location: object, *, total_size: int | None = None, verify_plain_hashes: bool = False) -> None:
        """Initialize the state with the location used by the first request.

        Args:
            location: Initial raw location whose file reference can later be replaced.
            total_size: Optional known size used to validate webfile responses.
            verify_plain_hashes: Whether the caller requires Telegram file hashes.
        """
        self.is_web_file = _is_input_web_file_location(location)
        if total_size is not None and not 0 <= total_size < 1 << 63:
            raise ValueError("total_size must fit a non-negative TL long")
        self.web_file_size = total_size if self.is_web_file else None
        self._web_file_version: tuple[int, str] | None = None
        if self.is_web_file:
            if verify_plain_hashes:
                raise ValueError("upload.getFileHashes cannot verify web files")
            if total_size is not None and not 0 <= total_size < 1 << 31:
                raise ValueError("web file size must fit a non-negative TL int")
            _validate_web_file_location(location)
        self._location = location
        self.cdn_redirect: CdnRedirect | None = None
        self.cdn_disabled = False
        self.end_offset: int | None = total_size
        self._identity = _download_location_identity(location)
        self._lock = asyncio.Lock()

    def web_file_part(self, result: object, *, offset: int, limit: int) -> bytes:
        """Check the webfile's reported size, version and byte range across requests.

        Args:
            result: Raw response to ``upload.getWebFile`` from the webfile DC.
            offset: First requested byte.
            limit: Maximum requested byte count.
        """
        if not isinstance(result, types.UploadWebFile):
            raise MediaDownloadError(f"unsupported upload.getWebFile response: {type(result).__name__}")
        version = (result.mtime, result.mime_type)
        if (
            not 0 <= result.size < 1 << 31
            or (self.web_file_size is not None and self.web_file_size != result.size)
            or (self._web_file_version is not None and self._web_file_version != version)
        ):
            raise MediaDownloadError("inconsistent web file metadata")
        if len(result.bytes) != max(0, min(limit, result.size - offset)):
            raise MediaDownloadError(f"inconsistent web file payload at offset {offset}")
        self.web_file_size = result.size
        self._web_file_version = version
        return result.bytes

    @property
    def current(self) -> object:
        """Return the currently active raw file location without waiting."""
        return self._location

    async def refresh(
        self,
        *,
        reference_deduper: _FileReferenceRefreshDeduper,
        refresher: FileReferenceRefresher,
        stale_location: object | None = None,
    ) -> object:
        """Refresh stale reference metadata once and retain it unless another refresh won.

        Args:
            reference_deduper: Coordinator sharing refresh work for the old reference.
            refresher: Sync or async callback returning an updated raw location.
            stale_location: Location used by the rejected request, another part may already have renewed it.
        """
        old_location = self._location
        if stale_location is not None and stale_location is not old_location:
            return old_location
        new_location = await reference_deduper.refresh(old_location, refresher)
        if _download_location_identity(new_location) != self._identity:
            raise MediaDownloadError("file identity changed during reference refresh")
        async with self._lock:
            if _file_reference_bytes(self._location) == _file_reference_bytes(old_location):
                self._location = new_location
                self.cdn_redirect = None
            return self._location


@dataclass(slots=True)
class _SharedRequest[T]:
    """Keep an in-flight request alive until its last waiter leaves.

    Attributes:
        task: File-reference or validation request shared by concurrent parts.
        waiters: Number of callers currently awaiting its result.
    """

    task: asyncio.Task[T]
    waiters: int = 0

    async def wait(self) -> T:
        """Wait independently and settle unneeded work when the last caller leaves."""
        self.waiters += 1
        try:
            return await asyncio.shield(self.task)
        finally:
            self.waiters -= 1
            if not self.waiters and not self.task.done():
                await _cancel_tasks({self.task})


class _FileReferenceRefreshDeduper:
    """Share concurrent stale-reference refreshes keyed by their old reference bytes."""

    def __init__(self) -> None:
        """Initialize the in-flight refresher registry."""
        self._pending: dict[bytes, _SharedRequest[object]] = {}
        self._lock = asyncio.Lock()

    async def refresh(self, location: object, refresher: FileReferenceRefresher) -> object:
        """Return a refreshed location while coalescing requests for the same stale reference.

        Args:
            location: Raw location with a possibly expired file reference.
            refresher: Sync or async callback producing its renewed location.
        """
        reference = _file_reference_bytes(location)
        if not reference:
            refreshed = refresher(location)
            return await refreshed if inspect.isawaitable(refreshed) else refreshed
        async with self._lock:
            task = self._pending.get(reference)
            if task is None or task.task.cancelling():
                task = _SharedRequest(asyncio.create_task(_call_file_reference_refresher(refresher, location)))
                self._pending[reference] = task
                record_metric("media.download.file_reference_refreshes", 1)
            else:
                record_metric("media.download.file_reference_refresh_deduped", 1)
        try:
            return await task.wait()
        finally:
            async with self._lock:
                if not task.waiters and self._pending.get(reference) is task:
                    del self._pending[reference]


async def _call_file_reference_refresher(refresher: FileReferenceRefresher, location: object) -> object:
    """Call a sync or async reference refresher and normalize it to an awaited result.

    Args:
        refresher: Callback returning a raw location directly or as an awaitable.
        location: Stale raw location supplied to the callback.
    """
    refreshed = refresher(location)
    return await refreshed if inspect.isawaitable(refreshed) else refreshed


async def _download_part_cached(
    request_part: Callable[[int, int], Awaitable[bytes]],
    range_cache: DownloadRangeCache,
    identity: bytes | str,
    offset: int,
    limit: int,
    location_state: _DownloadLocationState,
    plain_verifier: _PlainFileHashVerifier | None,
) -> bytes:
    """Share a cache producer and verify any bytes obtained from another producer.

    Args:
        request_part: Fetch and verify a single range from the current transfer.
        range_cache: Borrowed exact-range cache.
        identity: Precomputed digest or an original key for a custom cache implementation.
        offset: Requested part starting byte offset.
        limit: Protocol-legal requested part length.
        location_state: Current mutable raw location and refresh state.
        plain_verifier: Optional plain-file hash verifier run after cache retrieval.
    """
    produced_here = False

    async def fetch() -> bytes:
        """Complete verification before a cache owner can publish this range."""
        nonlocal produced_here
        payload = await request_part(offset, limit)
        produced_here = True
        return payload

    if isinstance(identity, bytes):
        payload = await range_cache._get_or_fetch((identity, offset, limit), fetch)
    else:
        payload = await range_cache.get_or_fetch(identity, offset, limit, fetch)
    if not produced_here and location_state.end_offset is None and len(payload) < limit:
        # A finite producer may have verified only a short prefix, which cannot establish EOF for this stream
        digest = identity if isinstance(identity, bytes) else range_cache._digest(identity)
        await range_cache._discard_invalid((digest, offset, limit), payload)
        if isinstance(identity, bytes):
            payload = await range_cache._get_or_fetch((identity, offset, limit), fetch)
        else:
            payload = await range_cache.get_or_fetch(identity, offset, limit, fetch)
        if not produced_here and len(payload) < limit:
            return await request_part(offset, limit)
    if plain_verifier is not None and not produced_here:
        try:
            await plain_verifier.verify(location_state.current, offset=offset, payload=payload)
        except MediaIntegrityError:
            digest = identity if isinstance(identity, bytes) else range_cache._digest(identity)
            await range_cache._discard_invalid((digest, offset, limit), payload)
            raise
    return payload


async def _download_part_with_reference_refresh(
    invoke: RawInvoker,
    *,
    location_state: _DownloadLocationState,
    offset: int,
    limit: int,
    precise: bool,
    cdn_supported: bool,
    request_timeout: float | None,
    max_retries: int,
    flood_sleep_threshold: int | None,
    retry_observer: DownloadRetryObserver | None,
    reference_deduper: _FileReferenceRefreshDeduper,
    file_reference_refresher: FileReferenceRefresher | None,
    plain_verifier: _PlainFileHashVerifier | None = None,
) -> bytes:
    """Retry a part once with a refreshed file reference when Telegram reports it stale.

    Args:
        invoke: Raw RPC invoker for file-part requests.
        location_state: Mutable location holder updated by successful refresh.
        offset: Requested part start byte.
        limit: Requested part length.
        precise: Whether to request precise 1 KiB alignment.
        cdn_supported: Whether CDN redirects are accepted.
        request_timeout: Optional request timeout in seconds.
        max_retries: Non-flood transient retry allowance.
        flood_sleep_threshold: Largest retryable flood wait in seconds.
        retry_observer: Optional observer notified before transient retries.
        reference_deduper: Shared stale-reference refresh coordinator.
        file_reference_refresher: Optional callback producing a renewed location.
        plain_verifier: Optional plain-file hash verifier.
    """
    for refresh_attempt in range(2):
        stale_location = location_state.current
        try:
            result = await _download_part(
                invoke,
                location_state=location_state,
                offset=offset,
                limit=limit,
                precise=precise,
                cdn_supported=cdn_supported,
                request_timeout=request_timeout,
                max_retries=max_retries,
                flood_sleep_threshold=flood_sleep_threshold,
                retry_observer=retry_observer,
            )
        except Exception as exc:
            if file_reference_refresher is None or refresh_attempt > 0 or not _is_file_reference_error(exc):
                raise
            record_metric("media.download.file_reference_refresh_attempts", 1)
            emit_event(
                _LOGGER,
                logging.WARNING,
                "media.download.file_reference_refresh",
                outcome="retry",
                offset=offset,
                limit=limit,
                error_type=type(exc).__name__,
            )
            renewed = await location_state.refresh(
                reference_deduper=reference_deduper, refresher=file_reference_refresher, stale_location=stale_location
            )
            if _file_reference_bytes(renewed) == _file_reference_bytes(stale_location):
                raise
        else:
            if isinstance(result, types.UploadFile):
                if plain_verifier is not None:
                    await plain_verifier.verify(stale_location, offset=offset, payload=result.bytes)
                    if location_state.end_offset is None and len(result.bytes) < limit:
                        plain_verifier.check_eof(offset + len(result.bytes))
                return result.bytes
            return result
    raise MediaDownloadError(f"download part at offset {offset} did not complete")


async def _download_part(
    invoke: RawInvoker,
    *,
    location_state: _DownloadLocationState,
    offset: int,
    limit: int,
    precise: bool,
    cdn_supported: bool,
    request_timeout: float | None,
    max_retries: int,
    flood_sleep_threshold: int | None,
    retry_observer: DownloadRetryObserver | None = None,
) -> types.UploadFile | bytes:
    """Request one file part with transient retry and server flood-pacing semantics.

    Args:
        invoke: Raw RPC invoker for the file request.
        location_state: Current file location and cached CDN redirect.
        offset: Requested range start byte.
        limit: Protocol-legal request length in bytes.
        precise: Whether to use Telegram's 1 KiB precise mode.
        cdn_supported: Whether Telegram may return a CDN redirect.
        request_timeout: Optional raw-RPC timeout in seconds.
        max_retries: Retry budget for non-flood transient failures.
        flood_sleep_threshold: Largest eligible flood wait in seconds, eligible waits retain the part's local window slot and use a separate 16-retry cap.
        retry_observer: Optional sync/async callback observing retry attempts.
    """
    location = location_state.current
    cdn_invoke = getattr(invoke, "invoke_cdn", None) if cdn_supported else None

    retries = _DownloadRetries(offset, limit, max_retries, flood_sleep_threshold, retry_observer)
    if location_state.is_web_file:
        if not 0 <= offset < 1 << 31:
            raise ValueError("web file offset must fit a non-negative TL int")
        record_metric("media.download.part_requests", 1)
        request = functions.UploadGetWebFile(location=location, offset=offset, limit=limit)
        web_result = await retries.invoke(
            invoke, request, request_timeout=request_timeout, retry=False, flood_sleep_threshold=0
        )
        return location_state.web_file_part(web_result, offset=offset, limit=limit)
    while True:
        record_metric("media.download.part_requests", 1)
        allow_cdn = callable(cdn_invoke) and not location_state.cdn_disabled
        redirect = location_state.cdn_redirect if allow_cdn else None
        if redirect is None:
            request = functions.UploadGetFile(
                precise=precise, cdn_supported=allow_cdn, location=location, offset=offset, limit=limit
            )
            try:
                result = await invoke(request, request_timeout=request_timeout, retry=False, flood_sleep_threshold=0)
            except Exception as exc:
                if (
                    isinstance(exc, RpcError)
                    and isinstance(location, types.InputTakeoutFileLocation)
                    and exc.rpc_error_name == "TAKEOUT_FILE_EMPTY"
                ):
                    return b""
                if not await retries.wait(exc):
                    raise
                # A concurrent request may have changed the route during the retry delay
                continue
            if isinstance(result, types.UploadFile):
                if len(result.bytes) > limit:
                    raise MediaDownloadError("oversized upload.getFile response")
                return result
            redirect = cdn_redirect_from_raw(result)
            if redirect is None:
                raise MediaDownloadError(f"unsupported upload.getFile response: {type(result).__name__}")
            if not allow_cdn:
                raise MediaDownloadError("unexpected CDN redirect when CDN downloads are disabled")
            if location_state.cdn_disabled:
                # A different part invalidated this token while the origin request was in flight
                continue
            if location_state.current is location:
                location_state.cdn_redirect = redirect
        assert callable(cdn_invoke)
        try:
            # Retry a failed hash lookup or aligned read without fetching already verified ciphertext again
            target_end = location_state.end_offset
            return await get_cdn_file_part(
                partial(retries.invoke, invoke, cdn_state=location_state),
                partial(retries.invoke, cdn_invoke, cdn_state=location_state),
                redirect,
                offset=offset,
                limit=limit,
                request_timeout=request_timeout,
                confirm_eof=target_end is None,
                target_end=target_end,
            )
        except _CdnRouteDisabled:
            continue
        except RpcError as error:
            if error.rpc_error_name not in {"FILE_TOKEN_INVALID", "REQUEST_TOKEN_INVALID"}:
                raise
            # Token rejection changes the route, independently of the transport retry budget
            location_state.cdn_disabled = True
            location_state.cdn_redirect = None
            record_metric("media.cdn.origin_fallbacks", 1)


class _CdnRouteDisabled(Exception):
    """Resume a pending part at the origin after a sibling rejected the CDN token."""


@dataclass(slots=True)
class _DownloadRetries:
    """Share one part's independent transport and flood-wait budgets across its data and metadata requests.

    Attributes:
        offset: File offset included in retry telemetry.
        limit: Range length included in retry telemetry.
        max_retries: Maximum number of transient transport retries.
        flood_sleep_threshold: Largest eligible server-directed flood delay.
        retry_observer: Optional callback tracking a transfer's observed failures.
        failures: Transport retries already used.
        floods: Server-directed waits already used.
    """

    offset: int
    limit: int
    max_retries: int
    flood_sleep_threshold: int | None
    retry_observer: DownloadRetryObserver | None = None
    failures: int = 0
    floods: int = 0

    async def invoke(
        self, route: RawInvoker, request: object, *, cdn_state: _DownloadLocationState | None = None, **kwargs: Any
    ) -> object:
        """Retry only this RPC, handing invalidated CDN tokens back to origin routing.

        Args:
            route: Origin or CDN invoker for this request.
            request: Generated data or metadata request.
            cdn_state: Shared location for a redirected transfer whose route can change while sleeping.
            **kwargs: Invocation controls forwarded to the chosen route.
        """
        while True:
            if cdn_state is not None and cdn_state.cdn_disabled:
                raise _CdnRouteDisabled
            try:
                return await route(request, **kwargs)
            except Exception as exc:
                if not await self.wait(exc):
                    raise
                if cdn_state is not None or isinstance(request, functions.UploadGetWebFile):
                    record_metric("media.download.part_requests", 1)

    async def wait(self, exc: Exception) -> bool:
        """Wait and return true when another attempt is permitted for this part.

        Args:
            exc: Failure of the latest data or metadata request.
        """
        if not _is_transient_download_error(exc, flood_sleep_threshold=self.flood_sleep_threshold):
            return False
        if isinstance(exc, FloodWait):
            if self.floods >= MAX_FLOOD_RETRIES_PER_PART:
                record_metric("media.download.flood_retry_budget_exhausted", 1)
                return False
            self.floods += 1
            attempt = self.floods
        else:
            if self.failures >= self.max_retries:
                return False
            self.failures += 1
            attempt = self.failures
        _emit_part_retry(
            offset=self.offset,
            limit=self.limit,
            attempt=attempt,
            max_retries=self.max_retries,
            error_type=type(exc).__name__,
            flood_wait_seconds=exc.seconds if isinstance(exc, FloodWait) else None,
        )
        if self.retry_observer is not None:
            observed = self.retry_observer(exc, attempt)
            if inspect.isawaitable(observed):
                await observed
        await _sleep_before_retry(exc, self.failures)
        return True


def _media_from_document(document: types.Document, *, raw: object) -> Media:
    """Build normalized media metadata and a full-size location from a raw document.

    Args:
        document: Raw Telegram document supplying identifiers and attributes.
        raw: Original enclosing raw object retained on the normalized record.
    """
    file_name = document_file_name(document.attributes)
    location = types.InputDocumentFileLocation(
        id=document.id, access_hash=document.access_hash, file_reference=document.file_reference, thumb_size=""
    )
    return Media(
        id=document.id,
        mime_type=document.mime_type,
        size=document.size,
        file_name=file_name,
        raw=raw,
        access_hash=document.access_hash,
        file_reference=document.file_reference,
        dc_id=document.dc_id,
        location=location,
    )


def _media_from_photo(photo: types.Photo, *, raw: object) -> Media:
    """Build normalized media metadata and the largest-photo location from a raw photo.

    Args:
        photo: Raw Telegram photo supplying identifiers and size variants.
        raw: Original enclosing raw object retained on the normalized record.
    """
    size, thumb_size = largest_photo_size(photo.sizes)
    location = (
        types.InputPhotoFileLocation(
            id=photo.id, access_hash=photo.access_hash, file_reference=photo.file_reference, thumb_size=thumb_size
        )
        if thumb_size
        else None
    )
    return Media(
        id=photo.id,
        mime_type="image/jpeg",
        size=size,
        raw=raw,
        access_hash=photo.access_hash,
        file_reference=photo.file_reference,
        dc_id=photo.dc_id,
        location=location,
    )


def _is_input_file_location(value: object) -> bool:
    """Identify raw Telegram input file-location objects without importing every variant.

    Args:
        value: Candidate raw object to inspect for its generated result type.
    """
    return getattr(type(value), "RESULT_TYPE", None) == "InputFileLocation"


def _is_input_web_file_location(value: object) -> bool:
    """Identify locations that must be retrieved through Telegram's webfile DC.

    Args:
        value: Candidate raw location, including maps and album art.
    """
    return getattr(type(value), "RESULT_TYPE", None) == "InputWebFileLocation"


def _validate_web_file_location(location: object) -> None:
    """Validate map dimensions and mutually exclusive cover sources before sending.

    Args:
        location: Generated Telegram webfile location.
    """
    if isinstance(location, types.InputWebFileGeoPointLocation):
        if not (
            16 <= location.w <= 1024
            and 16 <= location.h <= 1024
            and 13 <= location.zoom <= 20
            and 1 <= location.scale <= 3
        ):
            raise ValueError("invalid web file map dimensions, zoom or scale")
    elif isinstance(location, types.InputWebFileAudioAlbumThumbLocation):
        has_title = location.title is not None
        if has_title != (location.performer is not None) or has_title == (location.document is not None):
            raise ValueError("album art requires either a document or both title and performer")


def _resolve_range_cache(
    invoke: RawInvoker, range_cache: DownloadRangeCache | bool | None, *, max_bytes: int, read_ahead_bytes: int
) -> DownloadRangeCache | None:
    """Choose a caller-owned or login-scoped cache without sharing unrelated clients' results.

    Args:
        invoke: Request dispatcher supplying the connected login for high-level transfers.
        range_cache: Explicit instance, True for a client-owned cache or False to disable caching.
        max_bytes: Validated completed-payload limit for a client-owned cache.
        read_ahead_bytes: Speculative byte count requiring a cache unless explicitly disabled.
    """
    if isinstance(range_cache, DownloadRangeCache):
        return range_cache
    if range_cache is False or (range_cache is not True and not read_ahead_bytes):
        return None
    from miniproto.media.lanes import _MediaInvokeContext

    if isinstance(invoke, _MediaInvokeContext):
        return invoke.range_cache(max_bytes)
    raise ValueError("raw downloads need an explicit DownloadRangeCache for caching or read-ahead")


class _PrefetchInvoker:
    """Keep the original CDN route while assigning background priority to origin reads."""

    def __init__(self, invoke: RawInvoker) -> None:
        """Retain the routes of the current logical transfer.

        Args:
            invoke: Scheduled origin invoker, optionally supporting dedicated CDN routing.
        """
        self._invoke = invoke
        self.invoke_cdn = getattr(invoke, "invoke_cdn", None)

    async def __call__(self, request: object, **kwargs: Any) -> object:
        """Send an origin request at background priority.

        Args:
            request: Generated Telegram media request.
            kwargs: Raw transfer invocation options.
        """
        return await self._invoke(request, _media_priority="background", **kwargs)


def _prefetch_read_ahead(
    invoke: RawInvoker,
    *,
    location_state: _DownloadLocationState,
    precise: bool,
    cdn_supported: bool,
    request_timeout: float | None,
    max_retries: int,
    flood_sleep_threshold: int | None,
    range_cache: DownloadRangeCache | None,
    range_cache_key: bytes | str | None,
    start_offset: int,
    part_size: int,
    read_ahead_bytes: int,
    hard_end: int | None,
    reference_deduper: _FileReferenceRefreshDeduper,
    file_reference_refresher: FileReferenceRefresher | None,
    plain_verifier: _PlainFileHashVerifier | None,
) -> None:
    """Schedule aligned background cache fetches ahead of the yielded cursor.

    Args:
        invoke: Raw RPC invoker wrapped with background request priority.
        location_state: Mutable raw location used for prefetches and refreshes.
        precise: Whether planned prefetches use 1 KiB precise alignment.
        cdn_supported: Whether prefetched requests may use CDN redirects.
        request_timeout: Optional per-request timeout in seconds.
        max_retries: Non-flood transient retry allowance for prefetches.
        flood_sleep_threshold: Largest retryable server wait for prefetches.
        range_cache: Cache that owns best-effort background task lifecycle.
        range_cache_key: Precomputed digest or an original key for a custom cache implementation.
        start_offset: First byte after the latest yielded range.
        part_size: Target legal request size used to partition prefetches.
        read_ahead_bytes: Maximum speculative byte distance to schedule.
        hard_end: Known exclusive file end used to stop planning, the last aligned request may overfetch its tail.
        reference_deduper: Shared stale-reference refresh coordinator.
        file_reference_refresher: Optional callback producing a renewed location.
        plain_verifier: Optional verifier that must approve fetched bytes before caching.
    """
    if range_cache is None or range_cache_key is None or read_ahead_bytes <= 0:
        return
    alignment = _PRECISE_ALIGNMENT if precise else _ALIGNMENT
    if start_offset % alignment != 0:
        # Skip a short-read cursor that Telegram's request alignment cannot express
        record_metric("media.download.read_ahead_unaligned_skips", 1)
        return
    remaining = read_ahead_bytes
    current_offset = start_offset
    background_invoke = _PrefetchInvoker(invoke)
    while remaining > 0 and (hard_end is None or current_offset < hard_end):
        request_limit = _legal_request_limit(current_offset, min(part_size, remaining), precise=precise)
        if request_limit is None:
            break
        if hard_end is not None and current_offset + request_limit > hard_end:
            reduced = _legal_request_limit(current_offset, hard_end - current_offset, precise=precise)
            request_limit = reduced if reduced is not None else request_limit
        if request_limit <= 0:
            break
        offset_for_task = current_offset
        limit_for_task = request_limit

        async def fetch(offset: int = offset_for_task, limit: int = limit_for_task) -> bytes:
            """Retrieve one prefetched range using background transport priority.

            Args:
                offset: Captured starting byte offset for this background range.
                limit: Captured protocol-legal background request length.
            """

            return await _download_part_with_reference_refresh(
                background_invoke,
                location_state=location_state,
                offset=offset,
                limit=limit,
                precise=precise,
                cdn_supported=cdn_supported,
                request_timeout=request_timeout,
                max_retries=max_retries,
                flood_sleep_threshold=flood_sleep_threshold,
                retry_observer=None,
                reference_deduper=reference_deduper,
                file_reference_refresher=file_reference_refresher,
                plain_verifier=plain_verifier,
            )

        if isinstance(range_cache_key, bytes):
            if not range_cache._prefetch((range_cache_key, offset_for_task, limit_for_task), fetch):
                break
        else:
            range_cache.prefetch(range_cache_key, offset_for_task, limit_for_task, fetch)
        current_offset += request_limit
        remaining -= request_limit


def _file_reference_bytes(location: object) -> bytes:
    """Normalize a location's file reference to immutable bytes for identity comparisons.

    Args:
        location: Raw location whose ``file_reference`` field may have several byte-like types.
    """
    reference = getattr(location, "file_reference", b"")
    if isinstance(reference, bytes):
        return reference
    if isinstance(reference, bytearray | memoryview):
        return bytes(reference)
    if isinstance(reference, str):
        return reference.encode("utf-8")
    return b""


def _download_location_identity(location: object) -> tuple[object, ...]:
    """Capture the concrete file kind and all TL fields except its renewable reference.

    Args:
        location: Raw file location whose identity is pinned for the complete transfer.
    """
    fields = getattr(type(location), "TL_FIELDS", None)
    if fields is None:
        return type(location), location
    return (type(location), *(getattr(location, field.python_name) for field in fields if field.python_name != "file_reference"))  # fmt: skip


def _plain_location_identity(location: object) -> tuple[object, ...]:
    """Build the location fields that must remain stable during plain-hash verification.

    Args:
        location: Raw location whose identifier, access, thumbnail and reference fields are captured.
    """
    return (
        getattr(type(location), "QUALNAME", type(location).__qualname__),
        getattr(location, "id", None),
        getattr(location, "access_hash", None),
        getattr(location, "volume_id", None),
        getattr(location, "local_id", None),
        getattr(location, "secret", None),
        getattr(location, "thumb_size", None),
        _file_reference_bytes(location),
    )


def _is_file_reference_error(exc: Exception) -> bool:
    """Recognize raw RPC failures that request a refreshed file reference.

    Args:
        exc: Exception raised by a raw file request.
    """
    if not isinstance(exc, RpcError):
        return False
    return exc.rpc_error_name.upper() in {"FILE_REFERENCE_EMPTY", "FILE_REFERENCE_EXPIRED", "FILE_REFERENCE_INVALID"}


def _validate_download_options(
    offset: int,
    limit: int | None,
    part_size: int,
    max_retries: int,
    flood_sleep_threshold: int | None,
    max_buffer_size: int | None,
    concurrency: int,
    max_in_flight_bytes: int | None,
    adaptive_part_size: bool,
    max_part_size: int,
    range_cache_max_bytes: int,
    read_ahead_bytes: int,
    precise: bool = False,
) -> None:
    """Reject invalid transfer sizing, retry, cache and memory-window configuration.

    Args:
        offset: Requested non-negative starting byte offset.
        limit: Optional non-negative requested byte count.
        part_size: Initial KiB-aligned part size between 1 KiB and one MiB.
        max_retries: Non-negative non-flood transient retry budget.
        flood_sleep_threshold: Optional non-negative maximum retryable server wait.
        max_buffer_size: Legacy optional byte-window limit.
        concurrency: Positive requested concurrent-part count.
        max_in_flight_bytes: Preferred optional byte-window limit.
        adaptive_part_size: Feature setting used by the caller, without validation here.
        max_part_size: KiB-aligned adaptive ceiling between ``part_size`` and one MiB.
        range_cache_max_bytes: Positive capacity for implicitly created range caches.
        read_ahead_bytes: Non-negative speculative cache-fill length.
        precise: Whether to request precise alignment. The need for 1 KiB alignment is inferred separately.
    """
    if offset < 0:
        raise ValueError("offset must not be negative")
    if offset >= 1 << 63 or (limit is not None and offset + limit > 1 << 63):
        raise ValueError("requested file offsets must fit a signed 64-bit TL long")
    if offset % _PRECISE_ALIGNMENT:
        raise ValueError(f"download offset {offset} must be a multiple of 1024 bytes")
    if limit is not None and limit < 0:
        raise ValueError("limit must not be negative")
    if part_size < _PRECISE_ALIGNMENT:
        raise ValueError(f"part_size must be at least {_PRECISE_ALIGNMENT} bytes")
    if part_size > MAX_DOWNLOAD_CHUNK_SIZE:
        raise ValueError("part_size must not exceed 1 MiB")
    if part_size % _PRECISE_ALIGNMENT:
        raise ValueError("part_size must be a multiple of 1024 bytes")
    if not precise and part_size & (part_size - 1):
        raise ValueError("part_size must be a power of two")
    if max_part_size < _PRECISE_ALIGNMENT:
        raise ValueError(f"max_part_size must be at least {_PRECISE_ALIGNMENT} bytes")
    if max_part_size > MAX_DOWNLOAD_CHUNK_SIZE:
        raise ValueError("max_part_size must not exceed 1 MiB")
    if max_part_size % _PRECISE_ALIGNMENT:
        raise ValueError("max_part_size must be a multiple of 1024 bytes")
    if not precise and max_part_size & (max_part_size - 1):
        raise ValueError("max_part_size must be a power of two")
    if max_part_size < part_size:
        raise ValueError("max_part_size must be greater than or equal to part_size")
    if concurrency <= 0:
        raise ValueError("concurrency must be positive")
    if max_retries < 0:
        raise ValueError("max_retries must not be negative")
    if flood_sleep_threshold is not None and flood_sleep_threshold < 0:
        raise ValueError("flood_sleep_threshold must not be negative")
    byte_limit = max_in_flight_bytes if max_in_flight_bytes is not None else max_buffer_size
    if byte_limit is not None and byte_limit < part_size:
        raise ValueError("max_in_flight_bytes must be greater than or equal to part_size")
    if read_ahead_bytes < 0:
        raise ValueError("read_ahead_bytes must not be negative")
    if range_cache_max_bytes <= 0:
        raise ValueError("range_cache_max_bytes must be positive")
    del adaptive_part_size


class _ConcurrentDestinationWriter:
    """Serialize asynchronous writes and surface destination failure to every submitter."""

    def __init__(self, destination: _DestinationHandle, *, queue_size: int, sequential: bool = False) -> None:
        """Start the writer worker without extending the output ahead of received bytes.

        Args:
            destination: Handle ownership and rollback policy for the output.
            queue_size: Maximum queued writes admitted before submitters wait.
            sequential: Append in submitted order instead of seeking each write offset.
        """
        self._destination = destination
        # Split the same payload budget between a threaded staging batch and the admission queue
        capacity = max(1, queue_size) + 1
        self._batch_limit = min(8, capacity // 2) if destination.temporary_path is not None and not sequential else 1
        self._queue: asyncio.Queue[_WriteRequest] = asyncio.Queue(maxsize=capacity - self._batch_limit)
        self._stats = _DownloadWriterStats()
        self._threaded = destination.path is not None or isinstance(destination.handle, io.BufferedRandom)
        self._next_offset: int | None = None
        self._failure: BaseException | None = None
        self._closed = False
        self._acknowledgements: set[asyncio.Future[None]] = set()
        # Sequential output preserves a caller stream's chosen position and supports streams without seek
        self._sequential = sequential
        self._worker = asyncio.create_task(self._run())

    async def submit(self, offset: int, payload: bytes, *, wait_for_completion: bool = True) -> asyncio.Future[None]:
        """Queue a write and return its acknowledgement after optional completion waiting.

        Cancellation before admission releases any acquired queue slot. Destination failures propagate to pending acknowledgements.

        Args:
            offset: Destination byte offset when non-sequential seeking is enabled.
            payload: Bytes to write, ownership remains with the caller and no zeroization occurs.
            wait_for_completion: Await the acknowledgement before returning when true.
        """
        acknowledgement = asyncio.get_running_loop().create_future()
        request = _WriteRequest(offset, payload, 0.0, acknowledgement)
        try:
            await self._queue.put(request)
        except asyncio.QueueShutDown:
            if self._failure is not None:
                raise self._failure from None
            raise RuntimeError("destination writer is closed") from None
        # Queue admission and bookkeeping are atomic on this event loop
        request.queued_at = time.perf_counter()
        self._acknowledgements.add(acknowledgement)
        if wait_for_completion:
            await acknowledgement
        return acknowledgement

    async def close(self) -> _DownloadWriterStats:
        """Flush queued writes, await the worker and return timing statistics."""
        if not self._closed:
            self._closed = True
            self._queue.shutdown()
        await asyncio.shield(self._worker)
        if self._failure is not None:
            raise self._failure
        return self._stats

    async def abort(self) -> None:
        """Stop admission, discard queued writes and wait for the active writer operation."""
        if not self._closed:
            self._stop_writes(asyncio.CancelledError())
        await asyncio.shield(self._worker)

    async def _run(self) -> None:
        """Consume write requests until shutdown or terminal destination failure."""
        try:
            while True:
                try:
                    item = await self._queue.get()
                except asyncio.QueueShutDown:
                    await self._flush()
                    return
                started = time.perf_counter()
                self._stats.queued_seconds += max(started - item.queued_at, 0.0)
                if self._batch_limit > 1 and not self._queue.empty():
                    await self._write_batch(item, started)
                elif self._threaded:
                    await asyncio.to_thread(self._write, item.offset, item.payload)
                    self._acknowledge(item)
                else:
                    self._write(item.offset, item.payload)
                    self._acknowledge(item)
                self._stats.write_seconds += max(time.perf_counter() - started, 0.0)
                del item
        except BaseException as exc:
            self._failure = exc
            self._stop_writes(exc)

    async def _write_batch(self, first: _WriteRequest, started: float) -> None:
        """Send already available staging writes to the same worker without waiting for more parts.

        Args:
            first: Initial request already removed from the queue.
            started: Monotonic time when this batch began.
        """
        batch = [first]
        while len(batch) < self._batch_limit and not self._queue.empty():
            item = self._queue.get_nowait()
            self._stats.queued_seconds += max(started - item.queued_at, 0.0)
            batch.append(item)
        written = 0

        def write() -> None:
            """Record the successfully written prefix even when a later part fails."""
            nonlocal written
            for request in batch:
                self._write(request.offset, request.payload)
                written += 1

        try:
            await asyncio.to_thread(write)
        finally:
            for index in range(written):
                self._acknowledge(batch[index])

    def _acknowledge(self, item: _WriteRequest) -> None:
        """Release one completed write and notify its submitter on the event loop.

        Args:
            item: Request whose entire payload has been written.
        """
        self._stats.writes += 1
        self._acknowledgements.discard(item.acknowledgement)
        if not item.acknowledgement.done():
            item.acknowledgement.set_result(None)

    def _write(self, offset: int, payload: bytes) -> None:
        """Seek when required and require the destination to accept the full payload.

        Args:
            offset: Byte seek target for non-sequential output.
            payload: Bytes that the underlying output must write completely.
        """
        if not self._sequential and self._next_offset != offset:
            self._destination.handle.seek(offset)
        written = self._destination.handle.write(payload)
        if written != len(payload):
            raise MediaDownloadError(
                f"destination write at offset {offset} expected {len(payload)} bytes but wrote {written}"
            )

        self._next_offset = offset + written

    async def _flush(self) -> None:
        """Flush the output, moving path-backed blocking I/O off the event loop."""
        if self._threaded:
            await asyncio.to_thread(self._destination.handle.flush)
        else:
            self._destination.handle.flush()

    def _stop_writes(self, exc: BaseException) -> None:
        """Wake blocked submitters and fail all admitted writes on this event loop.

        Args:
            exc: Terminal failure or cancellation assigned to unresolved acknowledgements.
        """
        self._closed = True
        self._queue.shutdown(immediate=True)
        for acknowledgement in self._acknowledgements:
            if not acknowledgement.done():
                acknowledgement.set_exception(exc)
                # The caller may have already failed and abandoned its acknowledgement
                acknowledgement.exception()
        self._acknowledgements.clear()


def _record_writer_stats(stats: _DownloadWriterStats) -> None:
    """Emit writer queue and blocking-I/O metrics when at least one write completed.

    Args:
        stats: Aggregate durations in seconds and successfully committed write count.
    """
    if stats.writes <= 0:
        return
    record_metric("media.download.writer_writes", stats.writes)
    record_metric("media.download.writer_queue_seconds", stats.queued_seconds, unit="s")
    record_metric("media.download.writer_write_seconds", stats.write_seconds, unit="s")


class _AdaptivePartSizer:
    """Probe larger legal chunks until throughput regresses beyond the tolerated fraction."""

    def __init__(
        self,
        *,
        initial_size: int,
        max_size: int,
        total_bytes: int | None,
        enabled: bool,
        min_total_bytes: int = DEFAULT_ADAPTIVE_PART_SIZE_MIN_BYTES,
        min_samples: int = 4,
        worse_tolerance: float = 0.03,
    ) -> None:
        """Initialize adaptation thresholds and disable probing for unsuitable transfers.

        Args:
            initial_size: Starting legal request size in bytes.
            max_size: Maximum legal request size in bytes.
            total_bytes: Known transfer length or ``None`` when unknown.
            enabled: Whether adaptive probing is requested.
            min_total_bytes: Minimum known transfer size that enables probing, unknown-size transfers can also probe.
            min_samples: Full-part samples required before choosing a larger size.
            worse_tolerance: Relative throughput regression tolerated before settling.
        """
        self.current_size = initial_size
        self._max_size = max(initial_size, max_size)
        self._enabled = (
            enabled and initial_size < self._max_size and (total_bytes is None or total_bytes >= min_total_bytes)
        )
        self._min_samples = max(1, min_samples)
        self._worse_tolerance = worse_tolerance
        self._sample_count = 0
        self._sample_bytes = 0
        self._sample_started: float | None = None
        self._best_size = initial_size
        self._best_throughput: float | None = None
        self._settled = not self._enabled

    def on_success(self, *, requested_size: int, received_size: int, duration_s: float) -> None:
        """Record a full part and grow or settle only after enough comparable samples.

        Args:
            requested_size: Wire request size for the completed sample.
            received_size: Actual response bytes, short reads do not drive adaptation.
            duration_s: Measured part elapsed time in seconds.
        """
        if self._settled or requested_size != self.current_size or received_size < requested_size:
            return
        self._sample_count += 1
        self._sample_bytes += received_size
        ended = time.perf_counter()
        started = ended - duration_s
        self._sample_started = started if self._sample_started is None else min(self._sample_started, started)
        if self._sample_count < self._min_samples:
            return
        throughput = self._sample_bytes / max(ended - self._sample_started, 1e-9)
        previous = self.current_size
        if self._best_throughput is None:
            self._best_throughput = throughput
            self._best_size = self.current_size
            self._try_grow(previous=previous, reason="initial_sample")
            return
        if throughput >= self._best_throughput * (1.0 - self._worse_tolerance):
            self._best_throughput = throughput
            self._best_size = self.current_size
            self._try_grow(previous=previous, reason="throughput_improved")
            return
        self.current_size = self._best_size
        self._settled = True
        record_metric(
            "media.download.adaptive_part_size",
            self.current_size,
            attributes={"reason": "throughput_regressed", "previous_size": previous},
        )
        emit_event(
            _LOGGER,
            logging.DEBUG,
            "media.download.part_size",
            outcome="settled",
            previous_size=previous,
            current_size=self.current_size,
            reason="throughput_regressed",
        )

    def _try_grow(self, *, previous: int, reason: str) -> None:
        """Double the legal part size, reset samples or settle at the configured maximum.

        Args:
            previous: Previous request size recorded in metrics.
            reason: Metric/event explanation for this growth attempt.
        """
        if self.current_size >= self._max_size:
            self._settled = True
            return
        self.current_size = min(self._max_size, self.current_size * 2)
        self._sample_count = 0
        self._sample_bytes = 0
        self._sample_started = None
        record_metric(
            "media.download.adaptive_part_size",
            self.current_size,
            attributes={"reason": reason, "previous_size": previous},
        )
        emit_event(
            _LOGGER,
            logging.DEBUG,
            "media.download.part_size",
            outcome="increased",
            previous_size=previous,
            current_size=self.current_size,
            reason=reason,
        )


def _open_destination(destination: Destination, *, resume: bool) -> _DestinationHandle:
    """Open or wrap a download target with explicit ownership and rollback semantics.

    Args:
        destination: ``None``, a path-like target or caller-owned binary stream.
        resume: Reuse an existing path from its aligned size when true.

    ``None`` creates an internal buffer. New downloads write to a private sibling and publish atomically, following an existing symlink to its target. With ``resume`` enabled, the downloader retains a 1 KiB-aligned prefix. The returned cleanup policy discards unpublished staging files, restores resumed paths to their original contents and restores caller ``BytesIO`` data and position. Other caller streams remain open without rollback.
    """
    if destination is None:
        buffer = io.BytesIO()
        return _DestinationHandle(
            handle=buffer,
            path=None,
            should_close=False,
            discard_on_failure=True,
            existing_bytes=0,
            get_data=buffer.getvalue,
        )
    if isinstance(destination, str | os.PathLike):
        path = Path(cast(str | os.PathLike[str], destination))
        path.parent.mkdir(parents=True, exist_ok=True)
        target = path.resolve()
        temporary_path = None
        handle = None
        tail = b""
        existing = 0
        if resume:
            with suppress(FileNotFoundError):
                handle = target.open("r+b")
        if handle is None:
            descriptor, temporary_name = tempfile.mkstemp(dir=target.parent, prefix=f".{target.name}.", suffix=".tmp")
            temporary_path = Path(temporary_name)
            handle = os.fdopen(descriptor, "w+b")
        try:
            if temporary_path is None:
                existing = handle.seek(0, os.SEEK_END)
                aligned = existing // _PRECISE_ALIGNMENT * _PRECISE_ALIGNMENT
                if aligned != existing:
                    handle.seek(aligned)
                    tail = handle.read(existing - aligned)
                    record_metric("media.download.resume_realigned", 1)
                handle.seek(aligned)
            return _DestinationHandle(
                handle=handle,
                path=path,
                should_close=True,
                discard_on_failure=False,
                existing_bytes=existing,
                get_data=lambda: None,
                temporary_path=temporary_path,
                publication_path=target if temporary_path is not None else None,
                resume_tail=tail,
            )
        except BaseException:
            handle.close()
            if temporary_path is not None:
                temporary_path.unlink(missing_ok=True)
            raise
    restore_on_failure: Callable[[], None] | None = None
    if isinstance(destination, io.BytesIO):
        original_data = destination.getvalue()
        original_position = destination.tell()

        def restore_bytesio() -> None:
            """Restore caller-owned in-memory stream contents after a failed transfer."""
            destination.seek(0)
            destination.truncate(0)
            destination.write(original_data)
            destination.truncate(len(original_data))
            destination.seek(original_position)

        restore_on_failure = restore_bytesio
    return _DestinationHandle(
        handle=destination,
        path=None,
        should_close=False,
        discard_on_failure=False,
        existing_bytes=0,
        get_data=lambda: None,
        restore_on_failure=restore_on_failure,
    )


def _rollback_path(destination: _DestinationHandle) -> None:
    """Discard an incomplete output or restore the previous contents of a resumed path.

    Args:
        destination: Open destination and its original length and tail.
    """
    if destination.temporary_path is not None:
        try:
            destination.handle.close()
        finally:
            destination.temporary_path.unlink(missing_ok=True)
        return
    if destination.handle.closed:
        return
    try:
        if destination.resume_tail:
            destination.handle.seek(destination.existing_bytes - len(destination.resume_tail))
            destination.handle.write(destination.resume_tail)
        destination.handle.truncate(destination.existing_bytes)
        destination.handle.flush()
    finally:
        destination.handle.close()


async def _cleanup_failed_destination(destination: _DestinationHandle) -> None:
    """Restore the destination after its worker has settled.

    Args:
        destination: Destination ownership and rollback state for the failed transfer.
    """
    if destination.path is not None:
        await asyncio.to_thread(_rollback_path, destination)
        return
    if destination.restore_on_failure is not None:
        destination.restore_on_failure()
        return
    if destination.discard_on_failure:
        destination.handle.seek(0)
        destination.handle.truncate(0)
    if destination.should_close and not destination.handle.closed:
        destination.handle.close()


async def _cancel_tasks(pending: set[asyncio.Task[Any]]) -> None:
    """Cancel pending tasks once and join their finalizers before propagating caller cancellation.

    Args:
        pending: Outstanding tasks to cancel and gather with exceptions suppressed.
    """
    if not pending:
        return
    for task in pending:
        task.cancel()
    settled = asyncio.gather(*pending, return_exceptions=True)
    cancellation: asyncio.CancelledError | None = None
    while not settled.done():
        try:
            await asyncio.shield(settled)
        except asyncio.CancelledError as exc:
            if cancellation is None:
                cancellation = exc
    pending.clear()
    if cancellation is not None:
        raise cancellation


async def _call_progress(progress: ProgressCallback | None, current: int, total: int | None) -> None:
    """Invoke an optional sync or async progress callback with committed transfer bytes.

    Args:
        progress: Optional callback receiving ``(current, total)`` byte counts.
        current: Current committed/yielded operation bytes.
        total: Known operation bytes or ``None`` when unknown.
    """
    if progress is None:
        return
    result = progress(current, total)
    if inspect.isawaitable(result):
        await result


def _is_premium_flood(exc: Exception) -> bool:
    """Identify the premium flood-wait class without importing an optional subtype.

    Args:
        exc: Exception observed during a part request.
    """
    return isinstance(exc, FloodWait) and type(exc).__name__ == "FloodPremiumWait"


def _is_transient_download_error(exc: Exception, *, flood_sleep_threshold: int | None = 30) -> bool:
    """Classify retryable transport, timeout, server and eligible flood errors.

    Args:
        exc: Exception raised by a part request.
        flood_sleep_threshold: Maximum server flood wait in seconds accepted as retryable.
    """
    if isinstance(exc, FloodWait):
        return flood_sleep_threshold is not None and exc.seconds <= flood_sleep_threshold
    if isinstance(
        exc, ClientDisconnected | RequestTimeout | RpcTimeout | InternalServerError | TimeoutError | ConnectionError
    ):
        return True
    if not isinstance(exc, RpcError):
        return False
    if exc.code == -503 or (exc.code is not None and exc.code >= 500):
        return True
    if exc.code is not None:
        return False
    message = exc.message.casefold()
    return any(token in message for token in ("sender disconnected", "transport", "connection", "timed out", "timeout"))


def _emit_part_retry(
    *, offset: int, limit: int, attempt: int, max_retries: int, error_type: str, flood_wait_seconds: int | None = None
) -> None:
    """Emit observability records describing a retry and optional server wait duration.

    Args:
        offset: Retried part start byte.
        limit: Retried part request length in bytes.
        attempt: Retry/flood attempt number for this part.
        max_retries: Non-flood retry budget shown in telemetry.
        error_type: Exception type name used as a metric attribute.
        flood_wait_seconds: Optional server-prescribed delay in seconds.
    """
    record_metric("media.download.part_retries", 1, attributes={"error_type": error_type})
    fields: dict[str, object] = {
        "outcome": "retry",
        "offset": offset,
        "limit": limit,
        "attempt": attempt,
        "max_retries": max_retries,
        "error_type": error_type,
    }
    if flood_wait_seconds is not None:
        fields["flood_wait_seconds"] = flood_wait_seconds
        attrs = {"error_type": error_type}
        record_metric("media.download.flood_waits", 1, attributes=attrs)
        record_metric("media.download.flood_wait_seconds", flood_wait_seconds, unit="s", attributes=attrs)
    emit_event(_LOGGER, logging.WARNING, "media.download.part_retry", **fields)


async def _sleep_before_retry(exc: Exception, attempt: int = 0) -> None:
    """Sleep for server pacing or jittered transient backoff before retrying a part.

    Args:
        exc: Flood wait or other transient exception determining the sleep policy.
        attempt: Exponent passed to the backoff helper. Part retries pass their one-based non-flood failure count, the default ``0`` uses the base delay.
    """
    if isinstance(exc, FloodWait):
        # Use a one-second floor for zero waits and add at most 300 ms jitter to spread retry wakeups
        base = _MIN_FLOOD_SLEEP_S if exc.seconds <= 0 else float(exc.seconds)
        delay = base + random.uniform(0.0, _FLOOD_SLEEP_JITTER_S)  # noqa: S311
    else:
        delay = backoff_delay(attempt)
    if delay > 0:
        record_metric("media.download.retry_sleep_seconds", delay, unit="s")
    await asyncio.sleep(delay)


class _AdaptiveDownloadThrottle:
    """Reduce new request slots on connection failures or a premium flood wait.

    Ordinary flood waits retain their local slot, pause growth and feed the launch pacer. Disconnects and timeouts shrink the limit by one, with recovery after cooldown and eight clean completions. A premium flood wait keeps the limit at one for the rest of the transfer. Already admitted parts continue under the lower limit.
    """

    def __init__(self, max_limit: int, *, clock: Clock = time.monotonic) -> None:
        """Initialize a fixed upper window and an immediately usable current limit.

        Args:
            max_limit: Maximum concurrent request slots allowed by the caller.
            clock: Monotonic seconds source used for recovery cooldowns.
        """
        self.max_limit = max(1, max_limit)
        self.limit = self.max_limit
        self._clock = clock
        self._successes_since_change = 0
        self._cooldown_until = 0.0
        self._premium_fallback = False

    async def on_retry(self, exc: Exception, attempt: int) -> None:
        """Reduce on connection health failures and force one slot for premium floods.

        Args:
            exc: Retryable error that indicates flood pacing or connection health.
            attempt: Current retry/flood attempt number recorded in telemetry.
        """
        previous = self.limit
        if isinstance(exc, FloodWait):
            self._successes_since_change = 0
            self._cooldown_until = max(self._cooldown_until, self._clock() + max(float(exc.seconds), 2.0))
            if _is_premium_flood(exc):
                self._premium_fallback = True
                self.limit = 1
                record_metric(
                    "media.download.premium_flood_fallback",
                    1,
                    attributes={"attempt": attempt, "previous_limit": previous},
                )
            if self.limit != previous:
                record_metric(
                    "media.download.adaptive_throttle",
                    self.limit,
                    attributes={"reason": type(exc).__name__, "attempt": attempt, "previous_limit": previous},
                )
                emit_event(
                    _LOGGER,
                    logging.WARNING,
                    "media.download.throttle",
                    outcome="premium_fallback",
                    previous_limit=previous,
                    current_limit=self.limit,
                    reason=type(exc).__name__,
                    attempt=attempt,
                )
            return
        if isinstance(exc, ClientDisconnected | RequestTimeout | RpcTimeout | TimeoutError | ConnectionError):
            self.limit = max(1, self.limit - 1)
            self._successes_since_change = 0
            self._cooldown_until = max(self._cooldown_until, self._clock() + 2.0)
        if self.limit == previous:
            return
        record_metric(
            "media.download.adaptive_throttle",
            self.limit,
            attributes={"reason": type(exc).__name__, "attempt": attempt, "previous_limit": previous},
        )
        emit_event(
            _LOGGER,
            logging.WARNING,
            "media.download.throttle",
            outcome="reduced",
            previous_limit=previous,
            current_limit=self.limit,
            reason=type(exc).__name__,
            attempt=attempt,
        )

    def on_success(self) -> None:
        """Increase the active limit slowly after cooldown and enough clean completions."""
        if self._premium_fallback:
            return
        if self.limit >= self.max_limit:
            return
        if self._clock() < self._cooldown_until:
            return
        self._successes_since_change += 1
        if self._successes_since_change < 8:
            return
        previous = self.limit
        self.limit = min(self.max_limit, self.limit + 1)
        self._successes_since_change = 0
        record_metric(
            "media.download.adaptive_throttle", self.limit, attributes={"reason": "success", "previous_limit": previous}
        )
        emit_event(
            _LOGGER,
            logging.DEBUG,
            "media.download.throttle",
            outcome="increased",
            previous_limit=previous,
            current_limit=self.limit,
            reason="success",
        )


__all__ = [
    "DEFAULT_DOWNLOAD_CONCURRENCY",
    "DEFAULT_DOWNLOAD_IN_FLIGHT_BYTES",
    "DEFAULT_DOWNLOAD_PART_SIZE",
    "DEFAULT_RANGE_CACHE_BYTES",
    "MAX_DOWNLOAD_CHUNK_SIZE",
    "Destination",
    "DownloadRangeCache",
    "MediaDownloadError",
    "MediaDownloadResult",
    "MediaIntegrityError",
    "download_file",
    "download_location_from_media",
    "download_media",
    "iter_download",
    "iter_download_media",
    "media_from_raw",
]
