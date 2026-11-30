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
from heapq import merge
from pathlib import Path
from typing import Any, BinaryIO, cast

from miniproto._media_metadata import document_file_name, largest_photo_size
from miniproto.errors import ClientDisconnected, FloodWait, InternalServerError, RequestTimeout, RpcError, RpcTimeout
from miniproto.file_id import is_file_id, media_from_file_id, try_encode_file_id
from miniproto.media._io import run_io
from miniproto.media.cdn import CdnRedirect, cdn_redirect_from_raw, get_cdn_file_part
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
        self._lock = asyncio.Lock()

    @staticmethod
    def _cache_key(key: str, offset: int, limit: int) -> tuple[bytes, int, int]:
        """Hash the full caller identity without retaining its original text.

        Args:
            key: Complete caller-supplied media identity.
            offset: Exact starting byte offset partitioning cached ranges.
            limit: Exact requested byte length partitioning cached ranges.
        """
        return hashlib.sha256(key.encode("utf-8", errors="surrogatepass")).digest(), offset, limit

    async def get(self, key: str, offset: int, limit: int) -> bytes | None:
        """Return and refresh an exact cached range or ``None`` on a cache miss.

        Args:
            key: Stable media identity partitioning cache entries.
            offset: Exact starting byte offset of the desired range.
            limit: Exact requested byte length.
        """
        return await self._get(self._cache_key(key, offset, limit))

    async def _get(self, cache_key: tuple[bytes, int, int]) -> bytes | None:
        """Look up an already bounded identity and refresh its LRU position.

        Args:
            cache_key: Normalized digest, offset and length tuple.
        """
        async with self._lock:
            payload = self._entries.get(cache_key)
            if payload is None:
                record_metric("media.download.range_cache_misses", 1)
                return None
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
        await self._put(self._cache_key(key, offset, limit), payload)

    async def _put(self, cache_key: tuple[bytes, int, int], payload: bytes) -> None:
        """Retain a fitting range under the payload and completed-entry limits.

        Args:
            cache_key: Normalized digest, offset and length tuple.
            payload: Nonempty response bytes admitted under the payload budget.
        """
        if not payload or len(payload) > self.max_bytes:
            return
        async with self._lock:
            previous = self._entries.pop(cache_key, None)
            if previous is not None:
                self._size -= len(previous)
            self._entries[cache_key] = payload
            self._size += len(payload)
            while (self._size > self.max_bytes or len(self._entries) > self.max_entries) and self._entries:
                _old_key, old_payload = self._entries.popitem(last=False)
                self._size -= len(old_payload)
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
        cache_key = self._cache_key(key, offset, limit)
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
                await self._put(cache_key, payload)
                return payload
            finally:
                current = asyncio.current_task()
                async with self._lock:
                    if self._pending.get(cache_key) is current:
                        del self._pending[cache_key]

        async with self._lock:
            task = self._pending.get(cache_key)
            if task is None:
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
        if len(self._background) >= _MAX_BACKGROUND_PREFETCHES:
            # Skip excess speculation to keep background task count bounded
            record_metric("media.download.range_cache_prefetch_skipped", 1)
            return
        cache_key = self._cache_key(key, offset, limit)

        async def run() -> None:
            """Populate the cache and convert prefetch failures into telemetry only."""
            try:
                await self._get_or_fetch(cache_key, fetch)
            except Exception:
                record_metric("media.download.range_cache_prefetch_errors", 1)

        task = asyncio.create_task(run())
        self._background.add(task)
        task.add_done_callback(self._background.discard)

    async def clear(self) -> None:
        """Evict all values and cancel deduplicated or background cache tasks."""
        async with self._lock:
            pending = tuple(self._pending.values())
            background = tuple(self._background)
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
        end = offset + len(payload)
        for refresh_attempt in range(2):
            identity = _plain_location_identity(location)
            await self._ensure_identity(identity)
            try:
                intervals = await self._ensure_hash_coverage(location, offset, end)
                break
            except Exception as exc:
                if self._file_reference_refresher is None or refresh_attempt > 0 or not _is_file_reference_error(exc):
                    raise
                record_metric("media.download.file_reference_refresh_attempts", 1)
                location = await self._location_state.refresh(
                    reference_deduper=self._reference_deduper, refresher=self._file_reference_refresher
                )
        else:
            raise AssertionError("plain hash reference-refresh loop did not terminate")
        self._assert_identity(identity, offset=offset, limit=len(payload))
        for hash_offset, hash_limit, expected_hash in intervals:
            hash_end = hash_offset + hash_limit
            if offset <= hash_offset and hash_end <= end:
                block = payload[hash_offset - offset : hash_end - offset]
                verified = self._verify_digest(block, expected_hash, offset=hash_offset, limit=hash_limit)
                self._assert_identity(identity, offset=hash_offset, limit=hash_limit)
                self._remember_validated((identity, hash_offset, hash_limit, expected_hash), verified)
                continue
            verified = await self._validated_interval(identity, hash_offset, hash_limit, expected_hash)
            self._assert_identity(identity, offset=hash_offset, limit=hash_limit)
            overlap_start = max(offset, hash_offset)
            overlap_end = min(end, hash_end)
            actual_slice = payload[overlap_start - offset : overlap_end - offset]
            verified_slice = verified[overlap_start - hash_offset : overlap_end - hash_offset]
            if actual_slice != verified_slice:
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
                result = await _retry_download(
                    lambda request=request: self._invoke(
                        request, request_timeout=self._request_timeout, retry=False, flood_sleep_threshold=0
                    ),
                    offset=cursor,
                    limit=end - cursor,
                    max_retries=self._max_retries,
                    flood_sleep_threshold=self._flood_sleep_threshold,
                )
                if not isinstance(result, tuple | list) or not result:
                    raise MediaIntegrityError("hash coverage gap", offset=cursor, limit=end - cursor)
                before = len(self._hashes)
                self._remember_hashes(result, offset=cursor, limit=end - cursor)
                if len(self._hashes) == before:
                    raise MediaIntegrityError("hash response loop", offset=cursor, limit=end - cursor)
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
            if not isinstance(item, types.FileHash):
                raise MediaIntegrityError("invalid hash metadata", offset=0, limit=0)
            hash_offset = int(item.offset)
            hash_limit = int(item.limit)
            digest = bytes(item.hash)
            if (
                hash_offset < 0
                or hash_limit <= 0
                or hash_limit > self._MAX_HASH_INTERVAL
                or len(digest) != hashlib.sha256().digest_size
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
            target = min(remaining, MAX_DOWNLOAD_CHUNK_SIZE)
            wire_limit = _legal_request_limit(cursor, target, precise=self._precise)
            if wire_limit is None:
                wire_limit = _PRECISE_ALIGNMENT if self._precise else _ALIGNMENT
            payload = await _download_part_with_reference_refresh(
                self._invoke,
                location_state=self._location_state,
                offset=cursor,
                limit=wire_limit,
                precise=self._precise,
                cdn_supported=self._cdn_supported,
                request_timeout=self._request_timeout,
                max_retries=self._max_retries,
                flood_sleep_threshold=self._flood_sleep_threshold,
                retry_observer=None,
                reference_deduper=self._reference_deduper,
                file_reference_refresher=self._file_reference_refresher,
                plain_verifier=None,
            )
            self._assert_identity(identity, offset=cursor, limit=remaining)
            if not payload:
                raise MediaIntegrityError("hash interval coverage gap", offset=cursor, limit=remaining)
            take = min(remaining, len(payload))
            chunks.append(payload[:take])
            cursor += take
            remaining -= take
        return self._verify_digest(b"".join(chunks), expected_hash, offset=offset, limit=limit)

    @staticmethod
    def _verify_digest(payload: bytes, expected_hash: bytes, *, offset: int, limit: int) -> bytes:
        """Return ``payload`` after matching its SHA-256 digest, otherwise raise.

        Args:
            payload: Complete byte interval to hash, returned unchanged without zeroization.
            expected_hash: Expected SHA-256 digest bytes.
            offset: Interval start reported if hashes differ.
            limit: Interval length reported if hashes differ.
        """
        if hashlib.sha256(payload).digest() != expected_hash:
            record_metric("media.download.plain_hash_mismatches", 1)
            raise MediaIntegrityError("hash mismatch", offset=offset, limit=limit)
        record_metric("media.download.plain_hash_verified_bytes", limit, unit="bytes")
        return payload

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


_DEFAULT_RANGE_CACHE: DownloadRangeCache | None = None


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
        location: Telegram input file location to retrieve.
        offset: Starting byte offset, a multiple of 1 KiB, defaults to ``0``.
        limit: Exact byte count to yield. ``None`` uses ``total_size - offset`` when known, otherwise streams until EOF.
        part_size: Initial power-of-two request size from 1 KiB through one MiB, defaults to 512 KiB.
        progress: Optional synchronous or async ``(current, total)`` callback. ``current`` counts yielded bytes from this invocation, ``total`` is the effective finite range length or ``None`` for unknown EOF.
        precise: Request Telegram's 1 KiB precise mode, enabled automatically for offsets or parts that need it.
        cdn_supported: Allow Telegram to redirect requests to its CDN, defaults to ``True``. CDN hash verification is mandatory.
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
        range_cache: Borrowed cache instance or ``True`` for the shared cache. ``False`` disables caching, ``None`` selects the shared cache only when read-ahead is enabled.
        range_cache_key: Stable media identity required for caching and read-ahead, this raw-location API does not infer it.
        range_cache_max_bytes: Capacity for an implicitly created shared cache.
        read_ahead_bytes: Speculative cache-fill distance ahead of the consumer. Disabled for open-ended requests or finite ranges reaching the known EOF.
        verify_plain_hashes: Validate non-CDN chunks against complete Telegram hash intervals, fetching any missing bytes before yielding the requested slice.
        file_reference_refresher: Optional sync/async callback to renew an expired file reference once per part. The returned location must preserve its concrete type and every field except ``file_reference``.

    Yields:
        Contiguous ``bytes`` in increasing offset order. Progress advances when the consumer resumes after a yield. :func:`download_file` reports acknowledged writes and includes any retained resume prefix.

    Resource Lifetime:
        Close an iterator with ``await iterator.aclose()`` when stopping early. Closure cancels and joins its own part tasks. Shared cache producers and prefetch tasks remain cache-owned until completion or ``clear()``.
        The local byte window excludes cached payloads, background prefetch, extra CDN/plain-hash verification requests and any output the consumer retains.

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
        range_cache, max_bytes=range_cache_max_bytes, read_ahead_bytes=read_ahead_bytes
    )
    effective_max_in_flight_bytes = max_in_flight_bytes if max_in_flight_bytes is not None else max_buffer_size
    location_state = _DownloadLocationState(location)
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
        async for payload in parts:
            yield payload
    finally:
        await parts.aclose()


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
) -> AsyncGenerator[bytes]:
    """Coordinate ordered concurrent part requests for the public streaming API.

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
    """
    if limit == 0:
        await _call_progress(progress, 0, 0)
        return
    end_offset = None if limit is None else offset + limit
    next_request_offset = offset
    next_yield_offset = offset
    effective_precise = _resolve_precise_mode(offset, precise, part_size)
    effective_concurrency = concurrency if end_offset is not None else 1
    byte_window = max_in_flight_bytes or max(DEFAULT_DOWNLOAD_IN_FLIGHT_BYTES, part_size * effective_concurrency)
    window = _TransferWindow(byte_window)
    pending: set[asyncio.Task[tuple[int, bytes, int, int, bool]]] = set()
    charges: dict[int, int] = {}
    ready: dict[int, tuple[bytes, int, bool]] = {}
    reporter = _ProgressReporter(progress, limit if limit is not None else total_size)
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

    async def fetch(request_offset: int, wire_limit: int, expect_limit: int) -> tuple[int, bytes, int, int, bool]:
        """Fetch one scheduled range, normalize its length and record adaptation samples.

        Args:
            request_offset: Starting byte offset of the scheduled wire request.
            wire_limit: Protocol-legal request length and byte-window charge.
            expect_limit: Exact bytes required for the finite target after tail trimming.
        """
        if launch_pacer is not None and (throttle is None or throttle.limit > 1):
            await launch_pacer.wait()
        started = time.perf_counter()
        payload = await _download_part_cached(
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
            range_cache=range_cache,
            range_cache_key=range_cache_key,
            reference_deduper=reference_deduper,
            file_reference_refresher=file_reference_refresher,
            plain_verifier=plain_verifier,
        )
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
        part_sizer.on_success(
            requested_size=wire_limit, received_size=received, duration_s=max(time.perf_counter() - started, 1e-9)
        )
        return request_offset, payload, expect_limit, wire_limit, short_read

    def fill_window() -> None:
        """Launch legal parts until a slot, byte or target boundary prevents more work."""
        nonlocal next_request_offset
        while not exhausted and (end_offset is None or next_request_offset < end_offset):
            allowed = effective_concurrency if throttle is None else min(effective_concurrency, throttle.limit)
            if len(pending) >= allowed:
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
            charges[request_offset] = wire_limit
            pending.add(asyncio.create_task(fetch(request_offset, wire_limit, expect_limit)))
            record_metric("media.download.in_flight_bytes", window.in_flight_bytes, unit="bytes")
            next_request_offset += expect_limit

    try:
        fill_window()
        while pending or ready:
            current = ready.pop(next_yield_offset, None)
            if current is not None:
                payload, _expect_limit, short_read = current
                charge = charges.pop(next_yield_offset)
                if not payload:
                    window.release(charge)
                    exhausted = True
                    break
                try:
                    yield payload
                finally:
                    window.release(charge)
                downloaded += len(payload)
                next_yield_offset += len(payload)
                await reporter.report(downloaded)
                _prefetch_read_ahead(
                    invoke,
                    location_state=location_state,
                    precise=effective_precise,
                    cdn_supported=cdn_supported,
                    request_timeout=request_timeout,
                    max_retries=max_retries,
                    flood_sleep_threshold=flood_sleep_threshold,
                    range_cache=range_cache,
                    range_cache_key=range_cache_key,
                    start_offset=next_yield_offset,
                    part_size=part_sizer.current_size,
                    read_ahead_bytes=read_ahead_bytes,
                    hard_end=total_size,
                    reference_deduper=reference_deduper,
                    file_reference_refresher=file_reference_refresher,
                )
                if short_read:
                    exhausted = True
                fill_window()
                continue
            if not pending:
                break
            done, _ = await asyncio.wait(pending, return_when=asyncio.FIRST_COMPLETED)
            for task in done:
                pending.discard(task)
                request_offset, payload, expect_limit, _wire_limit, short_read = await task
                ready[request_offset] = (payload, expect_limit, short_read)
            if end_offset is not None:
                fill_window()
        if end_offset is not None and next_yield_offset != end_offset:
            raise MediaDownloadError(
                f"incomplete streamed download coverage for [{offset}, {end_offset}); stopped at {next_yield_offset}"
            )
        await reporter.finish(downloaded)
    except GeneratorExit:
        raise
    except BaseException:
        # Preserve the original failure while part finalizers settle through further cancellation
        with suppress(asyncio.CancelledError):
            await _cancel_tasks(pending)
        raise
    finally:
        try:
            await _cancel_tasks(pending)
        finally:
            for charge in charges.values():
                window.release(charge)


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
        location: Telegram input file location to retrieve.
        destination: ``None`` for in-memory bytes, a path to create/overwrite or an open binary stream written from its current position.
        offset: Starting byte offset, a multiple of 1 KiB, defaults to ``0``.
        limit: Exact requested byte count or ``None`` to continue until EOF.
        part_size: Initial power-of-two request size from 1 KiB through one MiB, defaults to 512 KiB.
        resume: Retain an existing path's 1 KiB-aligned prefix and fetch from ``offset`` plus that length, defaults to ``False``. It does not verify the retained prefix.
        progress: Optional synchronous or async ``(current, total)`` callback. ``current`` counts acknowledged operation bytes including a retained resume prefix, ``total`` is the effective ``limit`` or otherwise ``total_size``.
        precise: Request Telegram's 1 KiB precise mode, enabled automatically when required.
        cdn_supported: Permit CDN redirects and their mandatory block verification.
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
        range_cache: Borrowed cache instance or ``True`` for shared cache. ``False`` disables caching, ``None`` selects the shared cache only when read-ahead is enabled.
        range_cache_key: Stable media identity required for caching and read-ahead, this raw-location API does not infer it.
        range_cache_max_bytes: Capacity used by an implicit shared cache.
        read_ahead_bytes: Speculative cache-fill distance ahead of consumed parts. Disabled for open-ended requests or finite ranges reaching the known EOF.
        verify_plain_hashes: Verify non-CDN data against complete SHA-256 hash intervals, fetching missing interval bytes before writing the requested slice. Retained resume bytes are not checked.
        file_reference_refresher: Optional sync/async callback for one stale-reference refresh per part. The returned location must preserve its concrete type and every field except ``file_reference``.

    Returns:
        Metadata including the output path or stream. With ``destination=None``, ``data`` contains the downloaded bytes and ``destination`` holds the internal ``BytesIO``. Caller-provided streams remain open.

    Destination Ownership and Rollback:
        ``None`` creates an internal ``BytesIO``. Paths create parent directories and publish non-resume downloads using a private sibling and atomic replacement. A symlink continues to point to its original target. Resume reuses the aligned prefix (or the entire requested range when already available). Failure discards unpublished staging files, restores the original contents of resumed files, clears internal buffers and restores caller ``BytesIO`` contents and position. Other caller streams remain open without rollback.
        Failure cleanup joins owned part and writer tasks before restoring the destination, including under repeated cancellation. Secondary progress, write acknowledgement or cleanup errors do not replace the original failure. Progress callbacks remain cancellable during error reporting. Filesystem restoration errors are logged. Borrowed range-cache work remains cache-owned. Payload/key buffers are not explicitly zeroized. The local byte window excludes the writer queue, cached payloads, prefetch and extra hash-verification requests.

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
        range_cache, max_bytes=range_cache_max_bytes, read_ahead_bytes=read_ahead_bytes
    )
    effective_max_in_flight_bytes = max_in_flight_bytes if max_in_flight_bytes is not None else max_buffer_size
    location_state = _DownloadLocationState(location)
    reference_deduper = _FileReferenceRefreshDeduper()
    if limit is None and concurrency > 1 and total_size is not None:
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
        writer = _ConcurrentDestinationWriter(destination_handle, queue_size=max(1, concurrency), sequential=True)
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
        )
        try:
            async for payload in parts:
                acknowledgement = await writer.submit(
                    downloaded - verified_existing, payload, wait_for_completion=False
                )
                write_acks.append((acknowledgement, len(payload)))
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


async def iter_download_media(invoke: RawInvoker, media: object, **kwargs: Any) -> AsyncGenerator[bytes]:
    """Resolve a supported media object and stream it through :func:`iter_download`.

    Args:
        invoke: Async raw-RPC invoker used for file requests.
        media: A :class:`Media`, file ID, raw document/photo/message or input file location.
        kwargs: Download options forwarded to :func:`iter_download`, missing cache keys and total sizes are inferred when possible.

    Yields:
        Ordered byte chunks with the caching, CDN and integrity checks of :func:`iter_download`. Closing this wrapper closes its nested iterator and joins transfer-owned tasks, borrowed cache work remains cache-owned.

    Raises:
        MediaDownloadError: ``media`` cannot be resolved to an input file location.
        asyncio.CancelledError: The active stream is cancelled, transfer-owned part tasks are cancelled and joined.
    """
    location = download_location_from_media(media)
    if "range_cache_key" not in kwargs or kwargs.get("range_cache_key") is None:
        kwargs["range_cache_key"] = try_encode_file_id(location)
    total_size = kwargs.pop("total_size", None)
    if total_size is None:
        resolved = (
            media
            if isinstance(media, Media)
            else media_from_file_id(media)
            if is_file_id(media)
            else media_from_raw(media)
        )
        if resolved is not None:
            total_size = resolved.size
    iterator = iter_download(invoke, location, total_size=total_size, **kwargs)
    try:
        async for payload in iterator:
            yield payload
    finally:
        await iterator.aclose()


async def download_media(
    invoke: RawInvoker, media: object, destination: Destination = None, **kwargs: Any
) -> MediaDownloadResult:
    """Resolve media and materialize it through :func:`download_file`.

    Args:
        invoke: Async raw-RPC invoker used for file requests.
        media: A :class:`Media`, file ID, raw document/photo/message or input file location.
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
    location = download_location_from_media(media)
    if "range_cache_key" not in kwargs or kwargs.get("range_cache_key") is None:
        kwargs["range_cache_key"] = try_encode_file_id(location)
    total_size = kwargs.pop("total_size", None)
    if total_size is None:
        # Infer supported media sizes to enable concurrent requests when the caller omits limit
        resolved = (
            media
            if isinstance(media, Media)
            else media_from_file_id(media)
            if is_file_id(media)
            else media_from_raw(media)
        )
        if resolved is not None:
            total_size = resolved.size
    return await download_file(invoke, location, destination, total_size=total_size, **kwargs)


def download_location_from_media(media: object) -> object:
    """Resolve a media model, raw Telegram object, file ID or input location for download.

    Args:
        media: Supported high-level, raw, encoded or already-resolved media input.

    Returns:
        A raw Telegram ``InputFileLocation`` suitable for ``upload.getFile``.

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
    if _is_input_file_location(media):
        return media
    if isinstance(media, Message | types.Message):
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
        return types.InputPhotoFileLocation(
            id=media.id, access_hash=media.access_hash, file_reference=media.file_reference, thumb_size=thumb_size
        )
    raise MediaDownloadError(f"cannot resolve download location from {type(media).__name__}")


def media_from_raw(raw: object) -> Media | None:
    """Normalize supported raw Telegram media shapes into a :class:`Media` record.

    Args:
        raw: ``Media``, ``Message``, ``UpdateShortSentMessage``, document/photo media, document, photo or input file location.

    Returns:
        A normalized media record or ``None`` when ``raw`` is unsupported or absent.
    """
    if isinstance(raw, Media):
        return raw
    if raw is None:
        return None
    if isinstance(raw, Message):
        return media_from_raw(raw.media)
    if isinstance(raw, types.Message):
        media = media_from_raw(raw.media)
        return replace(media, raw=raw) if media is not None else None
    if isinstance(raw, types.UpdateShortSentMessage):
        return media_from_raw(raw.media)
    if isinstance(raw, types.MessageMediaDocument) and isinstance(raw.document, types.Document):
        return _media_from_document(raw.document, raw=raw)
    if isinstance(raw, types.Document):
        return _media_from_document(raw, raw=raw)
    if isinstance(raw, types.MessageMediaPhoto) and isinstance(raw.photo, types.Photo):
        return _media_from_photo(raw.photo, raw=raw)
    if isinstance(raw, types.Photo):
        return _media_from_photo(raw, raw=raw)
    if _is_input_file_location(raw):
        return Media(id=0, raw=raw, location=raw)
    return None


class _DownloadLocationState:
    """Renew references concurrently while retaining the transfer's original file identity."""

    def __init__(self, location: object) -> None:
        """Initialize the state with the location used by the first request.

        Args:
            location: Initial raw location whose file reference can later be replaced.
        """
        self._location = location
        self.cdn_redirect: CdnRedirect | None = None
        self._identity = _download_location_identity(location)
        self._lock = asyncio.Lock()

    @property
    def current(self) -> object:
        """Return the currently active raw file location without waiting."""
        return self._location

    async def refresh(
        self, *, reference_deduper: _FileReferenceRefreshDeduper, refresher: FileReferenceRefresher
    ) -> object:
        """Refresh stale reference metadata once and retain it unless another refresh won.

        Args:
            reference_deduper: Coordinator sharing refresh work for the old reference.
            refresher: Sync or async callback returning an updated raw location.
        """
        old_location = self._location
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
    range_cache: DownloadRangeCache | None,
    range_cache_key: str | None,
    reference_deduper: _FileReferenceRefreshDeduper,
    file_reference_refresher: FileReferenceRefresher | None,
    retry_observer: DownloadRetryObserver | None = None,
    plain_verifier: _PlainFileHashVerifier | None = None,
) -> bytes:
    """Fetch a part directly or through the exact-range cache, then optionally verify it.

    Args:
        invoke: Raw RPC invoker for the requested part.
        location_state: Current mutable raw location and refresh state.
        offset: Requested part starting byte offset.
        limit: Protocol-legal requested part length.
        precise: Whether to use precise 1 KiB file-request alignment.
        cdn_supported: Whether the request permits a CDN redirect.
        request_timeout: Optional per-request timeout in seconds.
        max_retries: Non-flood transient retry allowance.
        flood_sleep_threshold: Largest server flood wait retried in seconds.
        range_cache: Optional exact-range cache.
        range_cache_key: Stable cache identity required to use the cache.
        reference_deduper: Shared stale-reference refresh coordinator.
        file_reference_refresher: Optional callback supplying a renewed location.
        retry_observer: Optional sync/async listener for retry attempts.
        plain_verifier: Optional plain-file hash verifier run after cache retrieval.
    """
    use_range_cache = range_cache is not None and range_cache_key is not None

    async def fetch() -> bytes:
        """Fetch the uncached range while preserving reference-refresh retry behavior."""
        return await _download_part_with_reference_refresh(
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
            reference_deduper=reference_deduper,
            file_reference_refresher=file_reference_refresher,
            plain_verifier=None if use_range_cache else plain_verifier,
        )

    if not use_range_cache:
        return await fetch()
    assert range_cache is not None and range_cache_key is not None
    payload = await range_cache.get_or_fetch(range_cache_key, offset, limit, fetch)
    if plain_verifier is not None:
        await plain_verifier.verify(location_state.current, offset=offset, payload=payload)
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
        try:
            return await _download_part(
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
                plain_verifier=plain_verifier,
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
            await location_state.refresh(reference_deduper=reference_deduper, refresher=file_reference_refresher)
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
    plain_verifier: _PlainFileHashVerifier | None = None,
) -> bytes:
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
        plain_verifier: Optional non-CDN hash verifier for returned bytes.
    """
    location = location_state.current
    request = functions.UploadGetFile(
        precise=precise, cdn_supported=cdn_supported, location=location, offset=offset, limit=limit
    )

    async def fetch() -> types.UploadFile | bytes:
        """Use the origin until redirected, then retrieve the verified range from its CDN."""
        record_metric("media.download.part_requests", 1)
        redirect = location_state.cdn_redirect
        if redirect is None:
            result = await invoke(request, request_timeout=request_timeout, retry=False, flood_sleep_threshold=0)
            if isinstance(result, types.UploadFile):
                return result
            redirect = cdn_redirect_from_raw(result)
            if redirect is None:
                raise MediaDownloadError(f"unsupported upload.getFile response: {type(result).__name__}")
            if location_state.current is location:
                location_state.cdn_redirect = redirect
        cdn_invoke = getattr(invoke, "invoke_cdn", None)
        if not callable(cdn_invoke):
            raise MediaDownloadError("CDN redirect requires an invoker with dedicated CDN-DC routing")
        try:
            return await get_cdn_file_part(
                invoke, cdn_invoke, redirect, offset=offset, limit=limit, request_timeout=request_timeout
            )
        except RpcError as error:
            if (
                error.message in {"FILE_TOKEN_INVALID", "REQUEST_TOKEN_INVALID"}
                and location_state.cdn_redirect is redirect
            ):
                location_state.cdn_redirect = None
            raise

    result = await _retry_download(
        fetch,
        offset=offset,
        limit=limit,
        max_retries=max_retries,
        flood_sleep_threshold=flood_sleep_threshold,
        retry_observer=retry_observer,
    )
    if isinstance(result, types.UploadFile):
        if plain_verifier is not None:
            await plain_verifier.verify(location, offset=offset, payload=result.bytes)
        return result.bytes
    return result


async def _retry_download[T](
    operation: Callable[[], Awaitable[T]],
    *,
    offset: int,
    limit: int,
    max_retries: int,
    flood_sleep_threshold: int | None,
    retry_observer: DownloadRetryObserver | None = None,
) -> T:
    """Apply separate transport-error and server flood-wait budgets to an idempotent download operation.

    Args:
        operation: Repeatable data or metadata request.
        offset: File offset included in retry telemetry.
        limit: Range length included in retry telemetry.
        max_retries: Maximum number of transient transport retries.
        flood_sleep_threshold: Largest eligible server-directed flood delay.
        retry_observer: Optional callback tracking a transfer's observed failures.
    """
    failures = 0
    flood_retries = 0
    while True:
        try:
            return await operation()
        except Exception as exc:
            expired_token = isinstance(exc, RpcError) and exc.message in {"FILE_TOKEN_INVALID", "REQUEST_TOKEN_INVALID"}
            if not expired_token and not _is_transient_download_error(exc, flood_sleep_threshold=flood_sleep_threshold):
                raise
            if isinstance(exc, FloodWait):
                # Eligible flood waits consume their separate pacing budget
                flood_retries += 1
                if flood_retries > MAX_FLOOD_RETRIES_PER_PART:
                    record_metric("media.download.flood_retry_budget_exhausted", 1)
                    raise
                attempt = flood_retries
            else:
                failures += 1
                if failures > max_retries:
                    raise
                attempt = failures
            _emit_part_retry(
                offset=offset,
                limit=limit,
                attempt=attempt,
                max_retries=max_retries,
                error_type=type(exc).__name__,
                flood_wait_seconds=exc.seconds if isinstance(exc, FloodWait) else None,
            )
            if retry_observer is not None:
                observed = retry_observer(exc, attempt)
                if inspect.isawaitable(observed):
                    await observed
            await _sleep_before_retry(exc, failures)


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
    location = types.InputPhotoFileLocation(
        id=photo.id, access_hash=photo.access_hash, file_reference=photo.file_reference, thumb_size=thumb_size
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


def _resolve_range_cache(
    range_cache: DownloadRangeCache | bool | None, *, max_bytes: int, read_ahead_bytes: int
) -> DownloadRangeCache | None:
    """Choose an explicit, implicit shared or disabled range cache for a transfer.

    Args:
        range_cache: Explicit cache, ``True`` for shared cache or disabled value.
        max_bytes: Capacity required if a shared cache is selected.
        read_ahead_bytes: Positive value that requires an implicit shared cache.
    """
    if isinstance(range_cache, DownloadRangeCache):
        return range_cache
    if range_cache is False:
        return None
    if range_cache is True or read_ahead_bytes > 0:
        return _default_range_cache(max_bytes)
    return None


def _default_range_cache(max_bytes: int) -> DownloadRangeCache:
    """Return the process-local shared cache, replacing it when its capacity changes.

    Args:
        max_bytes: Required capacity for the shared cache.
    """
    global _DEFAULT_RANGE_CACHE
    if _DEFAULT_RANGE_CACHE is None or _DEFAULT_RANGE_CACHE.max_bytes != max_bytes:
        _DEFAULT_RANGE_CACHE = DownloadRangeCache(max_bytes=max_bytes)
    return _DEFAULT_RANGE_CACHE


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
    range_cache_key: str | None,
    start_offset: int,
    part_size: int,
    read_ahead_bytes: int,
    hard_end: int | None,
    reference_deduper: _FileReferenceRefreshDeduper,
    file_reference_refresher: FileReferenceRefresher | None,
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
        range_cache_key: Stable media identity to cache planned ranges under.
        start_offset: First byte after the latest yielded range.
        part_size: Target legal request size used to partition prefetches.
        read_ahead_bytes: Maximum speculative byte distance to schedule.
        hard_end: Known exclusive file end used to stop planning, the last aligned request may overfetch its tail.
        reference_deduper: Shared stale-reference refresh coordinator.
        file_reference_refresher: Optional callback producing a renewed location.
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

            async def background_invoke(request: object, **kwargs: Any) -> object:
                """Mark a raw request as background work before delegating it to the caller.

                Args:
                    request: Raw Telegram request to execute with background priority.
                    kwargs: Forwarded ``**kwargs`` transport options augmented with priority.
                """
                kwargs["_media_priority"] = "background"
                return await invoke(request, **kwargs)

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
            )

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
    message = exc.message.upper()
    name = exc.rpc_error_name.upper()
    return "FILE_REFERENCE" in message or "FILE_REFERENCE" in name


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
        part_size: Initial power-of-two part size between 1 KiB and one MiB.
        max_retries: Non-negative non-flood transient retry budget.
        flood_sleep_threshold: Optional non-negative maximum retryable server wait.
        max_buffer_size: Legacy optional byte-window limit.
        concurrency: Positive requested concurrent-part count.
        max_in_flight_bytes: Preferred optional byte-window limit.
        adaptive_part_size: Feature setting used by the caller, without validation here.
        max_part_size: Power-of-two adaptive ceiling between ``part_size`` and one MiB.
        range_cache_max_bytes: Positive capacity for implicitly created range caches.
        read_ahead_bytes: Non-negative speculative cache-fill length.
        precise: Whether to request precise alignment. The need for 1 KiB alignment is inferred separately.
    """
    del precise  # part sizes below 4 KiB auto-enable precise mode instead
    if offset < 0:
        raise ValueError("offset must not be negative")
    if offset % _PRECISE_ALIGNMENT:
        raise ValueError(f"download offset {offset} must be a multiple of 1024 bytes")
    if limit is not None and limit < 0:
        raise ValueError("limit must not be negative")
    if part_size < _PRECISE_ALIGNMENT:
        raise ValueError(f"part_size must be at least {_PRECISE_ALIGNMENT} bytes")
    if part_size > MAX_DOWNLOAD_CHUNK_SIZE:
        raise ValueError("part_size must not exceed 1 MiB")
    if part_size & (part_size - 1):
        # Powers of two divide one MiB and remain valid as the adaptive sizer doubles them
        raise ValueError("part_size must be a power of two")
    if max_part_size < _PRECISE_ALIGNMENT:
        raise ValueError(f"max_part_size must be at least {_PRECISE_ALIGNMENT} bytes")
    if max_part_size > MAX_DOWNLOAD_CHUNK_SIZE:
        raise ValueError("max_part_size must not exceed 1 MiB")
    if max_part_size & (max_part_size - 1):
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
        self._queue: asyncio.Queue[_WriteRequest | None] = asyncio.Queue()
        self._queue_slots = asyncio.Semaphore(max(1, queue_size))
        self._stats = _DownloadWriterStats()
        self._threaded = destination.path is not None or isinstance(destination.handle, io.BufferedRandom)
        self._state_lock = asyncio.Lock()
        self._terminal = asyncio.Event()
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
        loop = asyncio.get_running_loop()
        acknowledgement = loop.create_future()
        acknowledgement.add_done_callback(self._consume_acknowledgement)
        async with self._state_lock:
            if self._failure is not None:
                raise self._failure
            if self._closed:
                raise RuntimeError("destination writer is closed")
            self._acknowledgements.add(acknowledgement)
        slot_task = asyncio.create_task(self._queue_slots.acquire())
        terminal_task = asyncio.create_task(self._terminal.wait())
        admitted = False
        queued = False
        try:
            done, _pending = await asyncio.wait({slot_task, terminal_task}, return_when=asyncio.FIRST_COMPLETED)
            admitted = slot_task in done and not slot_task.cancelled()
            if not admitted:
                slot_task.cancel()
            terminal_task.cancel()
            await asyncio.gather(slot_task, terminal_task, return_exceptions=True)
            async with self._state_lock:
                if self._failure is not None or self._closed:
                    if admitted:
                        self._queue_slots.release()
                    exc = self._failure or RuntimeError("destination writer is closed")
                    if not acknowledgement.done():
                        acknowledgement.set_exception(exc)
                else:
                    self._queue.put_nowait(
                        _WriteRequest(
                            offset=offset,
                            payload=payload,
                            queued_at=time.perf_counter(),
                            acknowledgement=acknowledgement,
                        )
                    )
                    queued = True
            if not queued or wait_for_completion:
                await acknowledgement
        except asyncio.CancelledError:
            if not admitted and slot_task.done() and not slot_task.cancelled():
                with suppress(BaseException):
                    admitted = bool(slot_task.result())
            slot_task.cancel()
            terminal_task.cancel()
            await asyncio.gather(slot_task, terminal_task, return_exceptions=True)
            if admitted and not queued:
                self._queue_slots.release()
            if not acknowledgement.done():
                acknowledgement.cancel()
            raise
        return acknowledgement

    async def close(self) -> _DownloadWriterStats:
        """Flush queued writes, await the worker and return timing statistics."""
        async with self._state_lock:
            if not self._closed:
                self._closed = True
                self._terminal.set()
                if self._failure is None:
                    self._queue.put_nowait(None)
        await asyncio.shield(self._worker)
        if self._failure is not None:
            raise self._failure
        return self._stats

    async def abort(self) -> None:
        """Stop admission, discard queued writes and wait for the active writer operation."""
        async with self._state_lock:
            if not self._closed:
                self._closed = True
                self._terminal.set()
                self._fail_all_acknowledgements(asyncio.CancelledError())
                self._drain_queued_requests(asyncio.CancelledError())
                if not self._worker.done():
                    self._queue.put_nowait(None)
        await asyncio.shield(self._worker)

    async def _run(self) -> None:
        """Consume write requests until a flush sentinel or terminal destination failure."""
        while True:
            item = await self._queue.get()
            if item is not None:
                self._queue_slots.release()
            try:
                if item is None:
                    await self._flush()
                    return
                self._stats.queued_seconds += max(time.perf_counter() - item.queued_at, 0.0)
                started = time.perf_counter()
                if self._threaded:
                    await asyncio.to_thread(self._write, item.offset, item.payload)
                else:
                    self._write(item.offset, item.payload)
                self._stats.write_seconds += max(time.perf_counter() - started, 0.0)
                self._stats.writes += 1
            except BaseException as exc:
                self._set_acknowledgement_exception(item, exc)
                await self._record_failure(exc)
                return
            else:
                if item is not None and not item.acknowledgement.done():
                    item.acknowledgement.set_result(None)

    def _write(self, offset: int, payload: bytes) -> None:
        """Seek when required and require the destination to accept the full payload.

        Args:
            offset: Byte seek target for non-sequential output.
            payload: Bytes that the underlying output must write completely.
        """
        if not self._sequential:
            self._destination.handle.seek(offset)
        written = self._destination.handle.write(payload)
        if written != len(payload):
            raise MediaDownloadError(
                f"destination write at offset {offset} expected {len(payload)} bytes but wrote {written}"
            )

    async def _flush(self) -> None:
        """Flush the output, moving path-backed blocking I/O off the event loop."""
        if self._threaded:
            await asyncio.to_thread(self._destination.handle.flush)
        else:
            self._destination.handle.flush()

    async def _record_failure(self, exc: BaseException) -> None:
        """Publish the first writer failure and fail all queued acknowledgements.

        Args:
            exc: First terminal write/flush exception to propagate to submitters.
        """
        async with self._state_lock:
            if self._failure is None:
                self._failure = exc
            self._closed = True
            self._terminal.set()
            self._fail_all_acknowledgements(self._failure)
            self._drain_queued_requests(self._failure)

    def _fail_all_acknowledgements(self, exc: BaseException) -> None:
        """Set an exception on every unresolved submitted-write future.

        Args:
            exc: Terminal exception assigned to each unresolved future.
        """
        for acknowledgement in tuple(self._acknowledgements):
            if not acknowledgement.done():
                acknowledgement.set_exception(exc)

    def _drain_queued_requests(self, exc: BaseException) -> None:
        """Remove queued writes, release slots and fail their acknowledgements.

        Args:
            exc: Terminal exception assigned to drained write acknowledgements.
        """
        while True:
            try:
                queued = self._queue.get_nowait()
            except asyncio.QueueEmpty:
                return
            if queued is not None:
                self._queue_slots.release()
                self._set_acknowledgement_exception(queued, exc)

    @staticmethod
    def _set_acknowledgement_exception(item: _WriteRequest | None, exc: BaseException) -> None:
        """Fail one queued request's acknowledgement when it has not settled yet.

        Args:
            item: Optional queued write carrying the acknowledgement to fail.
            exc: Exception assigned if that acknowledgement remains unresolved.
        """
        if item is not None and not item.acknowledgement.done():
            item.acknowledgement.set_exception(exc)

    def _consume_acknowledgement(self, acknowledgement: asyncio.Future[None]) -> None:
        """Release acknowledgement bookkeeping and consume unobserved future errors.

        Args:
            acknowledgement: Settled/cancelled writer-completion future to unregister.
        """
        self._acknowledgements.discard(acknowledgement)
        if acknowledgement.cancelled():
            return
        with suppress(BaseException):
            acknowledgement.exception()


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
