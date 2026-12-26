"""Upload sources as concurrent Telegram file parts with bounded read-ahead."""

from __future__ import annotations

import asyncio
import hashlib
import inspect
import io
import logging
import os
import random
import secrets
import stat
import tempfile
import time
from collections.abc import AsyncGenerator, AsyncIterable, Awaitable, Callable, Iterable, Iterator
from contextlib import aclosing, suppress
from dataclasses import dataclass
from pathlib import Path
from typing import Any, BinaryIO, cast

from miniproto.errors import ClientDisconnected, FloodWait, InternalServerError, RequestTimeout, RpcError, RpcTimeout
from miniproto.media._io import run_io
from miniproto.media.retry import backoff_delay
from miniproto.observability import emit_event, get_logger, record_metric
from miniproto.raw import functions, types

DEFAULT_CHUNK_SIZE = 512 * 1024
BIG_FILE_THRESHOLD = 10 * 1024 * 1024
DEFAULT_UPLOAD_FLOOD_SLEEP_THRESHOLD = 30
# Eligible flood waits use a separate retry budget so server pacing does not exhaust transient retries
MAX_FLOOD_RETRIES_PER_PART = 16
_MIN_FLOOD_SLEEP_S = 1.0
_FLOOD_SLEEP_JITTER_S = 0.3
# The 45 s per-part default gives slow tail requests more time than the client's 30 s RPC default
DEFAULT_UPLOAD_PART_TIMEOUT = 45.0
# Read ahead by one concurrency window to reduce disk stalls during part sends
DEFAULT_UPLOAD_CONCURRENCY = 8
_MAX_TL_PARTS = (1 << 31) - 1
# Four file reads amortize the executor handoff while leaving room in the default queue
_FILE_BATCH_PARTS = 4
_SOURCE_BATCH_CHUNKS = 64
_LOGGER = get_logger("media.upload")

type ProgressCallback = Callable[[int, int | None], Awaitable[None] | None]
type FileSource = (
    str | os.PathLike[str] | bytes | bytearray | memoryview | BinaryIO | Iterable[bytes] | AsyncIterable[bytes]
)


class MediaUploadError(RuntimeError):
    """Raised for invalid part counts, incomplete sources or spools, and exhausted save failures.

    Transport, RPC, cancellation and source exceptions propagate unchanged. This error marks a part cap that cannot fit 512 KiB parts, a source that ends before its measured length or returns more bytes than requested, an incomplete temporary write, or a save result other than ``True`` or ``BoolTrue`` after retries are exhausted.
    """

    pass


type RawInvoker = Callable[..., Awaitable[object]]


@dataclass(frozen=True, slots=True)
class MediaUploadResult:
    """Upload metadata and the MTProto input-file reference to reuse.

    Attributes:
        file_id: Generated ID or ``int(file_id)`` supplied by the caller, including zero.
        name: File name sent to Telegram.
        size: Number of uploaded bytes, determined at EOF for streamed uploads.
        parts: Part count in the returned input-file reference.
        part_size: Final part size in bytes, a KiB-aligned divisor of 512 KiB.
        big: Whether the file was streamed or the measured source size exceeds 10 MiB.
        input_file: Matching Telegram small or big input-file reference.
        md5_checksum: Small-file MD5 of uploaded bytes, otherwise ``None``.
    """

    file_id: int
    name: str
    size: int
    parts: int
    part_size: int
    big: bool
    input_file: types.InputFile | types.InputFileBig
    md5_checksum: str | None = None


@dataclass(slots=True, repr=False)
class _PreparedUpload:
    """Hold a single source until upload and optional missing-part recovery finish.

    Attributes:
        name: Resolved upload filename.
        size: Known byte length, filled at EOF for direct streams.
        reader: Open path, spool or caller-owned seekable reader.
        data: Immutable byte source, including snapshots of mutable buffers.
        cleanup: Close an owned file or spool, never a borrowed reader.
        start: Initial reader offset used when seeking to a missing part.
        stamp: Original descriptor identity and modification metadata for regular files.
        spool: Whether this is the private spool owned exclusively by the upload.
        digests: Part fingerprints for readers without a stable descriptor.
    """

    name: str
    size: int
    reader: BinaryIO | None = None
    data: bytes | None = None
    cleanup: Callable[[], object] | None = None
    start: int = 0
    stamp: tuple[int, ...] | None = None
    spool: bool = False
    digests: list[bytes] | None = None


@dataclass(slots=True, repr=False)
class _UploadReplay:
    """Keep replayable bytes available only through the final sendMedia call.

    Attributes:
        _source: Prepared source transferred to this owner after a successful ordinary upload.
        _result: Original file identity and geometry.
        _max_retries: Per-part transient retry budget.
        _request_timeout: Per-part request timeout in seconds.
        _flood_sleep_threshold: Largest automatic flood sleep in seconds.
    """

    _source: _PreparedUpload | None = None
    _result: MediaUploadResult | None = None
    _max_retries: int = 0
    _request_timeout: float | None = None
    _flood_sleep_threshold: int | None = None

    async def __aenter__(self) -> _UploadReplay:
        """Return the lifetime owner for one upload and its final send."""
        return self

    async def __aexit__(self, exc_type: type[BaseException] | None, exc: BaseException | None, traceback: object | None) -> None:  # fmt: skip
        """Release retained input after the final send, preserving an earlier failure.

        Args:
            exc_type: Type of the failure being propagated, if any.
            exc: Original exception, if any.
            traceback: Original traceback, if any.
        """
        del exc_type, traceback
        source, self._source = self._source, None
        self._result = None
        if source is not None and source.cleanup is not None:
            try:
                await run_io(source.cleanup)
            except Exception as error:
                # Once sendMedia has succeeded a cleanup error must not invite a second send
                with suppress(Exception):
                    emit_event(_LOGGER, logging.ERROR, "media.upload.cleanup_failed", outcome="error", error_type=type(error).__name__, sent=exc is None)  # fmt: skip

    async def resend(self, invoke: RawInvoker, index: int) -> bool:
        """Resend an explicitly missing data part only if its original bytes remain available.

        Args:
            invoke: Upload invoker used to register the transfer and save the requested part.
            index: Zero-based part number reported by Telegram.
        """
        source, result = self._source, self._result
        if source is None or result is None or not 0 <= index < result.parts:
            return False
        offset = index * result.part_size
        size = min(result.part_size, result.size - offset)
        if source.data is not None:
            payload = source.data[offset : offset + size]
        else:
            reader = source.reader
            if reader is None:
                return False
            try:
                position = await run_io(reader.tell)
                try:
                    if source.stamp is not None and await run_io(_file_stamp, reader) != source.stamp:
                        return False
                    await run_io(reader.seek, source.start + offset)
                    payload = await _read_part(reader, size, source.size)
                    if source.stamp is not None and await run_io(_file_stamp, reader) != source.stamp:
                        return False
                    if source.digests is not None and hashlib.sha256(payload).digest() != source.digests[index]:
                        return False
                finally:
                    await run_io(reader.seek, position)
            except (OSError, ValueError, TypeError, MediaUploadError):
                return False
        await _register_transfer(invoke, result.size)
        await _save_part(
            invoke,
            file_id=result.file_id,
            part_index=index,
            total_parts=result.parts,
            payload=payload,
            big=result.big,
            max_retries=self._max_retries,
            request_timeout=self._request_timeout,
            flood_sleep_threshold=self._flood_sleep_threshold,
        )
        return True


async def _register_transfer(invoke: RawInvoker, size: int | None) -> None:
    """Register a transfer with scheduler-aware invokers.

    Args:
        invoke: Request callable that may also support transfer registration.
        size: Measured upload length or an unknown stream size.
    """
    register = getattr(invoke, "register_transfer", None)
    if callable(register):
        registered = register(size)
        if inspect.isawaitable(registered):
            await registered


async def upload_file(
    invoke: RawInvoker,
    source: FileSource,
    *,
    file_name: str | None = None,
    part_size: int = DEFAULT_CHUNK_SIZE,
    concurrency: int = DEFAULT_UPLOAD_CONCURRENCY,
    progress: ProgressCallback | None = None,
    file_id: int | None = None,
    max_retries: int = 2,
    max_buffer_size: int | None = None,
    request_timeout: float | None = None,
    flood_sleep_threshold: int | None = DEFAULT_UPLOAD_FLOOD_SLEEP_THRESHOLD,
    max_file_parts: int | None = 4000,
    streaming: bool = False,
    _replay: _UploadReplay | None = None,
) -> MediaUploadResult:
    """Upload a source as MTProto file parts and return its input-file handle.

    Args:
        invoke: Raw request callable used to save each part.
        source: Path, bytes, readable stream or synchronous/asynchronous byte iterable. This function opens paths and leaves caller-owned readers open. Blocking reads and synchronous iteration run in worker threads.
        file_name: Optional override for the Telegram file name.
        part_size: KiB-aligned divisor of 512 KiB, in bytes, defaults to 512 KiB. The function increases it when needed to meet ``max_file_parts``.
        concurrency: Maximum active save tasks, defaults to eight. Regular file readers can queue up to ``max(2, concurrency)`` more parts. In-memory buffers and streamed sources avoid that queue.
        progress: Optional callback receiving ``(completed_bytes, total_bytes)`` after accepted parts, serialized in completion order. While an asynchronous callback is pending, completed parts accumulate into its next byte count.
        file_id: Optional ID converted with ``int`` and used verbatim, including zero. Absent IDs are generated non-zero.
        max_retries: Shared retry budget per part for transient non-flood failures and non-true save results, defaults to two.
        max_buffer_size: Optional validation threshold for the initial ``part_size * concurrency``. It does not cap queued payloads or account for later part-size growth.
        request_timeout: Per-part timeout in seconds, ``None`` selects 45 seconds.
        flood_sleep_threshold: Largest retryable server flood wait in seconds, defaults to 30, ``None`` disables flood retries. Each part allows up to 16 eligible flood retries outside ``max_retries``.
        max_file_parts: Maximum part count, defaults to 4000, ``None`` disables the cap. Parts grow to the next supported size up to 512 KiB when needed. Unknown-length sources cannot spool more than this count times 512 KiB.
        streaming: Send document parts as they become available with ``upload.saveBigFilePart``, without spooling or changing the requested part size. Progress totals are ``None`` until EOF. This always returns ``InputFileBig`` and cannot be used with ``InputMediaUploadedPhoto``.
        _replay: Internal lifetime owner for missing-part recovery during the final send. Streaming sources never retain data for recovery.

    Returns:
        The completed file metadata and a matching ``InputFile`` or ``InputFileBig``.

    Raises:
        ValueError: If options are invalid or the normalized source is empty.
        TypeError: If a streamed source yields an unsupported chunk type.
        MediaUploadError: If part-count constraints cannot be met, the source or spool is incomplete or Telegram rejects a part.
        asyncio.CancelledError: The upload is cancelled, active producer and part tasks are cancelled and joined once part-transfer execution has started.

    The small-file checksum covers all uploaded bytes. Short nonempty reads are combined into complete parts, with a partial final part when needed. An EOF before the measured length fails the upload. Seekable readers start at their initial offset and remain at their final read position. By default, one-shot streams and iterables are consumed into an owned temporary spool before any part is sent. Cleanup closes the spool on success, setup or transfer failure, or cancellation, preserving an existing failure if spool closure also fails. With ``streaming=True``, exceeding the fixed part cap can fail after earlier parts were sent.
    """
    _validate_upload_options(
        part_size, concurrency, max_retries, max_buffer_size, flood_sleep_threshold, max_file_parts
    )
    if request_timeout is None:
        request_timeout = DEFAULT_UPLOAD_PART_TIMEOUT
    started = time.perf_counter()
    if not isinstance(streaming, bool):
        raise TypeError("streaming must be a bool")
    if streaming and not isinstance(source, str | os.PathLike | bytes | bytearray | memoryview):
        prepared = _PreparedUpload(name=file_name or _source_name(source), size=0)
    else:
        prepared = await _prepare_upload_source(source, file_name=file_name, chunk_size=part_size, max_file_parts=max_file_parts)  # fmt: skip
    cleanup_pending = True
    try:
        if (not streaming or prepared.data is not None or prepared.reader is not None) and prepared.size <= 0:
            raise ValueError("empty file upload is not supported")
        if not streaming:
            part_size = _part_size_for_part_limit(prepared.size, part_size, max_file_parts)
        else:
            max_file_parts = min(max_file_parts or _MAX_TL_PARTS, _MAX_TL_PARTS)
            if prepared.size > max_file_parts * part_size:
                raise MediaUploadError(f"file requires more than {max_file_parts} streamed upload parts")
        if (
            _replay is not None
            and not streaming
            and prepared.reader is not None
            and prepared.stamp is None
            and not prepared.spool
        ):
            prepared.digests = []
        await _register_transfer(invoke, None if streaming else prepared.size)
        actual_file_id = secrets.randbits(63) or 1 if file_id is None else int(file_id)
        if not -(1 << 63) <= actual_file_id < 1 << 63:
            raise ValueError("file_id must fit a signed 64-bit TL long")
        total_parts = 0 if streaming else (prepared.size + part_size - 1) // part_size
        if total_parts > _MAX_TL_PARTS:
            raise MediaUploadError("upload part count exceeds the TL int range")
        is_big = streaming or prepared.size > BIG_FILE_THRESHOLD
        md5 = None if is_big else hashlib.md5(usedforsecurity=False)
        completed = 0
        completed_parts = 0
        progress_task: asyncio.Future[object] | None = None
        reported: tuple[int, int | None] | None = None

        def report_progress() -> None:
            """Deliver the latest committed byte count once the previous callback has finished."""
            nonlocal reported, progress_task
            if progress is None:
                return
            if progress_task is not None:
                if not progress_task.done():
                    return
                progress_task.result()
                progress_task = None
            total = prepared.size if total_parts else None
            if reported == (completed, total):
                return
            reported = (completed, total)
            update = progress(completed, total)
            if inspect.isawaitable(update):
                progress_task = asyncio.ensure_future(update)

        pending: set[asyncio.Task[None]] = set()
        failed = False

        async def upload_part(part_index: int, payload: bytes, part_count: int) -> None:
            """Save one queued part and serialize byte-count progress updates.

            Args:
                part_index: Zero-based Telegram part index.
                payload: Exact bytes for this part.
                part_count: Final data part count, or -1 before streaming EOF.
            """
            nonlocal completed, completed_parts, failed
            if failed:
                return
            try:
                await _save_part(
                    invoke,
                    file_id=actual_file_id,
                    part_index=part_index,
                    total_parts=part_count,
                    payload=payload,
                    big=is_big,
                    max_retries=max_retries,
                    request_timeout=request_timeout,
                    flood_sleep_threshold=flood_sleep_threshold,
                )
                completed += len(payload)
                completed_parts += bool(payload)
                report_progress()
            except BaseException:
                # A sibling may already be runnable before gather or TaskGroup delivers our failure
                failed = True
                raise

        def account_part(payload: bytes) -> None:
            """Hash bytes once in source order before their first save attempt.

            Args:
                payload: Complete immutable payload for one ordinary part.
            """
            if md5 is not None:
                md5.update(payload)
            if prepared.digests is not None:
                prepared.digests.append(hashlib.sha256(payload).digest())

        async def send_memory(data: bytes | io.BytesIO) -> None:
            """Allocate each slice only when its worker is ready for another request.

            Args:
                data: Immutable source snapshot or a built-in in-memory reader.
            """
            nonlocal total_parts
            count = prepared.size // part_size if streaming else total_parts
            indices = iter(range(count))

            async def worker() -> None:
                """Claim consecutive part numbers on the event loop before awaiting each save."""
                for index in indices:
                    if failed:
                        return
                    offset = index * part_size
                    if isinstance(data, bytes):
                        payload = data[offset : offset + part_size]
                    else:
                        expected = min(part_size, prepared.size - offset)
                        payload = data.read(expected)
                        if len(payload) != expected:
                            raise MediaUploadError(
                                f"upload source ended before its measured size of {prepared.size} bytes"
                            )
                    account_part(payload)
                    await upload_part(index, payload, -1 if streaming else total_parts)
                    del payload
                    if (index + 1) % concurrency == 0 and index + 1 < count:
                        # Give cancellation and progress a turn even when the invoker never suspends
                        await asyncio.sleep(0)

            if count == 1:
                await worker()
            elif count:
                pending.update(asyncio.create_task(worker()) for _ in range(min(count, concurrency)))
                await asyncio.gather(*pending)
            if streaming:
                assert isinstance(data, bytes)
                total_parts = (len(data) + part_size - 1) // part_size
                await upload_part(count, data[count * part_size :], total_parts)

        async def send_reader(reader: BinaryIO) -> None:
            """Overlap sequential reads with a bounded set of persistent send workers.

            Args:
                reader: Measured binary source positioned at its initial upload offset.
            """
            if total_parts == 1:
                payload = await _read_part(reader, prepared.size, prepared.size)
                account_part(payload)
                await upload_part(0, payload, 1)
                return
            queue: asyncio.Queue[tuple[int, bytes]] = asyncio.Queue(maxsize=max(2, concurrency))

            async def produce() -> None:
                """Fill complete parts in order, then let all workers drain the queue."""
                index = 0
                can_batch = type(reader) in (io.FileIO, io.BufferedReader, io.BufferedRandom) and (
                    prepared.stamp is not None or prepared.spool
                )
                while not failed and index < total_parts:
                    # Dispatch the first part promptly and keep the next reads inside the queue budget
                    count = min(_FILE_BATCH_PARTS, total_parts - index, queue.maxsize - queue.qsize())
                    if index and can_batch and count > 1:
                        batch = await run_io(
                            _read_file_batch, reader, index * part_size, prepared.size, part_size, count
                        )
                        for payload in batch:
                            expected = min(part_size, prepared.size - index * part_size)
                            if len(payload) != expected:
                                payload = await _read_part(reader, expected, prepared.size, initial=payload)
                            account_part(payload)
                            await queue.put((index, payload))
                            index += 1
                        del batch
                    else:
                        expected = min(part_size, prepared.size - index * part_size)
                        payload = await _read_part(reader, expected, prepared.size)
                        account_part(payload)
                        await queue.put((index, payload))
                        index += 1
                    del payload
                queue.shutdown()

            async def worker() -> None:
                """Send one queued part at a time until the producer reaches EOF."""
                while not failed:
                    try:
                        index, payload = await queue.get()
                    except asyncio.QueueShutDown:
                        return
                    await upload_part(index, payload, total_parts)
                    del payload

            pending.add(asyncio.create_task(produce()))
            pending.update(asyncio.create_task(worker()) for _ in range(min(total_parts, concurrency)))
            await asyncio.gather(*pending)

        async def send_stream(stream: object) -> None:
            """Pull the next full part only when a save slot is free and finalize after all saves.

            Args:
                stream: Unmeasured caller source or normalized path reader.
            """
            nonlocal total_parts
            index = 0
            slots = asyncio.Semaphore(concurrency)
            owner = asyncio.current_task()
            stopping = False

            async def save(index: int, payload: bytes) -> None:
                """Release one streaming slot and propagate child cancellation to a stalled source.

                Args:
                    index: Zero-based part number.
                    payload: One complete part sent before EOF.
                """
                try:
                    await upload_part(index, payload, -1)
                except asyncio.CancelledError:
                    # TaskGroup alone treats a self-cancelled save as a successful child
                    if not stopping and owner is not None and not owner.cancelling():
                        owner.cancel()
                    raise
                if not failed:
                    slots.release()

            parts = _streaming_parts(stream, part_size=part_size, max_file_parts=max_file_parts)
            async with aclosing(parts):
                try:
                    async with asyncio.TaskGroup() as group:
                        try:
                            while True:
                                await slots.acquire()
                                payload = await anext(parts)
                                if len(payload) < part_size:
                                    break
                                group.create_task(save(index, payload))
                                index += 1
                        except BaseException:
                            stopping = True
                            raise
                except ExceptionGroup as failures:
                    if len(failures.exceptions) == 1:
                        raise failures.exceptions[0] from None
                    raise
            if completed_parts != index:
                raise asyncio.CancelledError
            # Telegram requires an empty marker when EOF follows a full part, excluding it from the count
            total_parts = index + bool(payload)
            prepared.size = index * part_size + len(payload)
            await upload_part(index, payload, total_parts)

        try:
            if prepared.data is not None:
                await send_memory(prepared.data)
            elif streaming:
                await send_stream(prepared.reader if prepared.reader is not None else source)
            elif type(prepared.reader) is io.BytesIO:
                await send_memory(prepared.reader)
            else:
                assert prepared.reader is not None
                await send_reader(prepared.reader)
            while progress_task is not None:
                await progress_task
                report_progress()
            if completed != prepared.size or completed_parts != total_parts:
                raise MediaUploadError("saved upload parts do not match the measured source size")
        except BaseException:
            duration_ms = (time.perf_counter() - started) * 1000
            pending_futures: set[asyncio.Future[Any]] = set()
            pending_futures.update(pending)
            if progress_task is not None:
                pending_futures.add(progress_task)
            await _cancel_pending(pending_futures)
            with suppress(Exception):
                record_metric(
                    "media.upload.errors",
                    1,
                    attributes={"big": is_big, "parts": total_parts, "concurrency": concurrency},
                )
                emit_event(
                    _LOGGER,
                    40,
                    "media.upload",
                    outcome="error",
                    size_bytes=prepared.size,
                    parts=total_parts,
                    part_size=part_size,
                    concurrency=concurrency,
                    big=is_big,
                    duration_ms=duration_ms,
                )
            raise

        if _replay is None or streaming:
            cleanup_pending = False
            if prepared.cleanup is not None:
                await run_io(prepared.cleanup)
        duration_ms = (time.perf_counter() - started) * 1000
        throughput_bytes_s = prepared.size / max(duration_ms / 1000, 1e-9)
        record_metric(
            "media.upload.bytes",
            prepared.size,
            unit="bytes",
            attributes={"big": is_big, "parts": total_parts, "concurrency": concurrency},
        )
        record_metric(
            "media.upload.duration",
            duration_ms,
            unit="ms",
            attributes={"big": is_big, "parts": total_parts, "concurrency": concurrency},
        )
        record_metric(
            "media.upload.throughput",
            throughput_bytes_s,
            unit="bytes/s",
            attributes={"big": is_big, "parts": total_parts, "concurrency": concurrency},
        )
        emit_event(
            _LOGGER,
            20,
            "media.upload",
            outcome="success",
            size_bytes=prepared.size,
            parts=total_parts,
            part_size=part_size,
            concurrency=concurrency,
            big=is_big,
            duration_ms=duration_ms,
            throughput_bytes_s=throughput_bytes_s,
        )
        checksum = md5.hexdigest() if md5 is not None else None
        if is_big:
            input_file = types.InputFileBig(id=actual_file_id, parts=total_parts, name=prepared.name)
        else:
            input_file = types.InputFile(
                id=actual_file_id, parts=total_parts, name=prepared.name, md5_checksum=checksum or ""
            )
        result = MediaUploadResult(
            file_id=actual_file_id,
            name=prepared.name,
            size=prepared.size,
            parts=total_parts,
            part_size=part_size,
            big=is_big,
            input_file=input_file,
            md5_checksum=checksum,
        )
        if _replay is not None and not streaming:
            _replay._source = prepared
            _replay._result = result
            _replay._max_retries = max_retries
            _replay._request_timeout = request_timeout
            _replay._flood_sleep_threshold = flood_sleep_threshold
            cleanup_pending = False
        return result
    finally:
        if cleanup_pending and prepared.cleanup is not None:
            with suppress(Exception):
                await run_io(prepared.cleanup)


def _validate_upload_options(
    part_size: int,
    concurrency: int,
    max_retries: int,
    max_buffer_size: int | None,
    flood_sleep_threshold: int | None = None,
    max_file_parts: int | None = None,
) -> None:
    """Validate upload window, retry, flood-pacing and part-count options.

    Args:
        part_size: Requested KiB-aligned part size in bytes.
        concurrency: Number of in-flight request slots.
        max_retries: Non-flood retry count per part.
        max_buffer_size: Optional validation threshold for the initial concurrent payload window, without counting read-ahead or later part-size growth.
        flood_sleep_threshold: Optional non-negative retryable flood-wait maximum.
        max_file_parts: Optional positive Telegram part-count limit.
    """
    if part_size <= 0:
        raise ValueError("part_size must be positive")
    if part_size % 1024:
        raise ValueError("part_size must be a multiple of 1024 bytes")
    if part_size > DEFAULT_CHUNK_SIZE:
        raise ValueError("part_size must not exceed 512 KiB")
    if DEFAULT_CHUNK_SIZE % part_size:
        raise ValueError("part_size must divide 512 KiB exactly")
    if concurrency <= 0:
        raise ValueError("concurrency must be positive")
    if max_retries < 0:
        raise ValueError("max_retries must not be negative")
    if flood_sleep_threshold is not None and flood_sleep_threshold < 0:
        raise ValueError("flood_sleep_threshold must not be negative")
    if max_file_parts is not None and max_file_parts <= 0:
        raise ValueError("max_file_parts must be positive")
    ceiling = part_size * concurrency if max_buffer_size is None else max_buffer_size
    if ceiling < part_size * concurrency:
        raise ValueError("max_buffer_size is lower than the configured upload concurrency window")


def _part_size_for_part_limit(size: int, part_size: int, max_file_parts: int | None) -> int:
    """Select the smallest supported part size that satisfies the part cap.

    Args:
        size: Exact source size in bytes.
        part_size: Initially validated part size in bytes.
        max_file_parts: Optional maximum number of Telegram parts.
    """
    if max_file_parts is None:
        return part_size
    total_parts = (size + part_size - 1) // part_size
    if total_parts <= max_file_parts:
        return part_size
    required = (size + max_file_parts - 1) // max_file_parts
    adjusted = next(
        (
            candidate
            for candidate in (1024 << power for power in range(10))
            if candidate >= max(part_size, required) and candidate <= DEFAULT_CHUNK_SIZE
        ),
        None,
    )
    if adjusted is None:
        raise MediaUploadError(f"file requires more than {max_file_parts} upload parts at the maximum part size")
    return adjusted


def _file_stamp(reader: BinaryIO) -> tuple[int, ...] | None:
    """Identify a regular file and its last known content and metadata changes.

    Args:
        reader: Open binary file descriptor used for the original upload.
    """
    try:
        info = os.fstat(reader.fileno())
    except (AttributeError, OSError):
        return None
    if not stat.S_ISREG(info.st_mode):
        return None
    return info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns


def _open_upload_path(path: Path, file_name: str | None) -> _PreparedUpload:
    """Open and measure the same descriptor in a single worker call.

    Args:
        path: Local file to open for reading.
        file_name: Optional name sent to Telegram.
    """
    # A FIFO without a writer would block on open despite having no measurable upload size
    if path.stat().st_size <= 0:
        raise ValueError("empty file upload is not supported")
    handle = path.open("rb")
    reader = handle.__enter__()
    try:
        stamp = _file_stamp(reader)
        size = stamp[2] if stamp is not None else path.stat().st_size
        return _PreparedUpload(name=file_name or path.name or "file", size=size, reader=reader, cleanup=lambda: handle.__exit__(None, None, None), stamp=stamp)  # fmt: skip
    except BaseException:
        handle.__exit__(None, None, None)
        raise


def _measure_reader(source: object, file_name: str | None) -> _PreparedUpload | None:
    """Measure a seekable reader and return it at its original offset.

    Args:
        source: Candidate caller-owned reader.
        file_name: Optional override for the reader's filename.
    """
    if not _is_seekable_reader(source):
        return None
    reader = cast(BinaryIO, source)
    start = reader.tell()
    try:
        reader.seek(0, os.SEEK_END)
        size = reader.tell() - start
    finally:
        reader.seek(start)
    regular = type(reader) is io.FileIO or (type(reader) is io.BufferedReader and type(reader.raw) is io.FileIO)
    stamp = _file_stamp(reader) if regular else None
    return _PreparedUpload(name=file_name or _source_name(source), size=size, reader=reader, start=start, stamp=stamp)


async def _prepare_upload_source(source: FileSource, *, file_name: str | None, chunk_size: int, max_file_parts: int | None) -> _PreparedUpload:  # fmt: skip
    """Normalize replayable sources directly and materialize one-shot sources.

    Args:
        source: Input path, bytes, stream or iterable.
        file_name: Optional file-name override.
        chunk_size: Spool/read chunk size in bytes.
        max_file_parts: Optional part cap limiting the total size of one-shot sources.
    """
    if isinstance(source, bytes | bytearray | memoryview):
        data = bytes(source)
        return _PreparedUpload(name=file_name or "file", size=len(data), data=data)
    if isinstance(source, str | os.PathLike):
        path = Path(cast(str | os.PathLike[str], source))
        return await run_io(_open_upload_path, path, file_name, on_cancel=lambda prepared: prepared.cleanup and prepared.cleanup())  # fmt: skip
    if _has_read(source):
        if type(source) is io.BytesIO:
            measured = _measure_reader(source, file_name)
        else:
            measured = await run_io(_measure_reader, source, file_name)
        if measured is not None:
            return measured
    return await _materialize_unknown_source(source, file_name=file_name, chunk_size=chunk_size, max_file_parts=max_file_parts)  # fmt: skip


def _next_chunks(iterator: Iterator[bytes], remaining: int) -> tuple[list[bytes], bool]:
    """Collect up to 64 synchronous chunks without reading past a sendable part.

    Args:
        iterator: Synchronous producer consumed outside the event loop.
        remaining: Bytes missing from the current part or remaining before the size check.
    """
    batch: list[bytes] = []
    for _ in range(_SOURCE_BATCH_CHUNKS):
        try:
            item = next(iterator)
        except StopIteration:
            return batch, True
        payload = _coerce_chunk(item)
        if payload:
            batch.append(payload)
            remaining -= len(payload)
            if remaining <= 0:
                break
    return batch, False


async def _source_chunks(
    source: object, *, chunk_size: int, max_bytes: int | None, streaming: bool = False
) -> AsyncGenerator[bytes]:
    """Read an unmeasured byte source while limiting the final read to one byte beyond the cap.

    Args:
        source: Caller-owned reader or byte iterable.
        chunk_size: Maximum synchronous or asynchronous reader request size.
        max_bytes: Accepted byte ceiling, enforced by the consumer before each write or send.
        streaming: End synchronous batches at the next sendable part instead of the spool write boundary.
    """
    if _has_read(source):
        size = 0
        while True:
            read_size = chunk_size - size % chunk_size
            if max_bytes is not None:
                read_size = min(read_size, max_bytes - size + 1)
            payload, eof = await _read_chunk_threaded(cast(BinaryIO, source), read_size)
            if len(payload) > read_size:
                raise MediaUploadError("upload source returned more bytes than requested")
            if payload:
                yield payload
                size += len(payload)
            if eof:
                break
    elif hasattr(source, "__aiter__"):
        async for chunk in cast(AsyncIterable[bytes], source):
            yield _coerce_chunk(chunk)
    else:
        iterator = iter(cast(Iterable[bytes], source))
        size = 0
        boundary = chunk_size if streaming else DEFAULT_CHUNK_SIZE
        while True:
            remaining = boundary - size % boundary
            if max_bytes is not None:
                remaining = min(remaining, max_bytes - size + 1)
            batch, finished = await run_io(_next_chunks, iterator, remaining)
            for payload in batch:
                size += len(payload)
                yield payload
            if finished:
                break


async def _streaming_parts(source: object, *, part_size: int, max_file_parts: int | None) -> AsyncGenerator[bytes]:
    """Yield full Telegram parts immediately and a final short or empty part at EOF.

    Args:
        source: Unmeasured reader or byte iterable.
        part_size: Fixed size of each non-final part.
        max_file_parts: Optional account limit, the signed TL part count still applies.
    """
    part_limit = min(max_file_parts or _MAX_TL_PARTS, _MAX_TL_PARTS)
    cap = part_limit * part_size
    size = 0
    buffer = io.BytesIO()
    chunks = _source_chunks(source, chunk_size=part_size, max_bytes=cap, streaming=True)
    async with aclosing(chunks):
        checkpoints = 0
        async for chunk in chunks:
            size += len(chunk)
            if size > cap:
                raise MediaUploadError(f"file requires more than {part_limit} streamed upload parts")
            buffered = buffer.tell()
            if not buffered and len(chunk) == part_size:
                yield chunk
            elif buffered + len(chunk) < part_size:
                buffer.write(chunk)
            else:
                cursor = 0
                if buffered:
                    cursor = part_size - buffered
                    buffer.write(chunk[:cursor])
                    yield buffer.getvalue()
                    buffer = io.BytesIO()
                while len(chunk) - cursor >= part_size:
                    yield chunk[cursor : cursor + part_size]
                    cursor += part_size
                if cursor < len(chunk):
                    buffer.write(chunk[cursor:])
            checkpoints += 1
            if checkpoints == _SOURCE_BATCH_CHUNKS:
                # An immediate producer can emit empty or tiny chunks indefinitely
                checkpoints = 0
                await asyncio.sleep(0)
    if not size:
        raise ValueError("empty file upload is not supported")
    yield buffer.getvalue()


async def _materialize_unknown_source(source: object, *, file_name: str | None, chunk_size: int, max_file_parts: int | None) -> _PreparedUpload:  # fmt: skip
    """Spool an unknown-length source to a temporary replayable binary reader.

    Args:
        source: Non-seekable reader or synchronous/asynchronous chunk iterable.
        file_name: Optional file-name override.
        chunk_size: Requested read size in bytes for reader sources.
        max_file_parts: Optional part cap checked before each temporary-file write.
    """
    temporary = await run_io(tempfile.TemporaryFile, "w+b", on_cancel=lambda handle: handle.close())
    size = 0
    max_source_size = None if max_file_parts is None else max_file_parts * DEFAULT_CHUNK_SIZE
    chunks_since_checkpoint = 0
    buffer = bytearray()

    async def flush_buffer() -> None:
        """Write all admitted small chunks together and discard the copied bytes."""
        if buffer:
            if await run_io(temporary.write, buffer) != len(buffer):
                raise MediaUploadError("incomplete write to upload spool")
            buffer.clear()

    def rewind() -> None:
        """Finish all writes and position the private spool for upload."""
        temporary.flush()
        temporary.seek(0)

    try:
        async with aclosing(_source_chunks(source, chunk_size=chunk_size, max_bytes=max_source_size)) as chunks:
            async for payload in chunks:
                next_size = size + len(payload)
                if max_source_size is not None and next_size > max_source_size:
                    raise MediaUploadError(
                        f"file requires more than {max_file_parts} upload parts at the maximum part size"
                    )
                if len(payload) >= DEFAULT_CHUNK_SIZE:
                    await flush_buffer()
                    if await run_io(temporary.write, payload) != len(payload):
                        raise MediaUploadError("incomplete write to upload spool")
                else:
                    buffer.extend(payload)
                    if len(buffer) >= DEFAULT_CHUNK_SIZE or next_size == max_source_size:
                        await flush_buffer()
                size = next_size
                chunks_since_checkpoint += 1
                if chunks_since_checkpoint >= _SOURCE_BATCH_CHUNKS:
                    # Even an infinite sequence of empty chunks must allow cancellation
                    chunks_since_checkpoint = 0
                    await asyncio.sleep(0)
        await flush_buffer()
        await run_io(rewind)
        return _PreparedUpload(name=file_name or _source_name(source), size=size, reader=cast(BinaryIO, temporary), cleanup=temporary.close, spool=True)  # fmt: skip
    except BaseException:
        with suppress(Exception):
            await run_io(temporary.close)
        raise


def _read_file_batch(reader: BinaryIO, offset: int, total: int, part_size: int, count: int) -> list[bytes]:
    """Read adjacent regular-file parts in one worker handoff, stopping on any short read.

    Args:
        reader: Measured local file positioned at the first unread part.
        offset: Byte count already read from the upload.
        total: Exact upload size.
        part_size: Maximum bytes per part.
        count: Maximum number of remaining read-ahead slots to fill.
    """
    parts = []
    for _ in range(count):
        size = min(part_size, total - offset)
        payload = reader.read(size)
        parts.append(payload)
        if len(payload) != size:
            break
        offset += size
    return parts


async def _read_part(reader: BinaryIO, expected: int, total: int, *, initial: bytes | None = None) -> bytes:
    """Combine short reads until the measured part is complete.

    Args:
        reader: Open binary source at the part offset.
        expected: Exact byte count for this part.
        total: Measured file length to report on premature EOF.
        initial: Optional prefix from a short regular-file batch.
    """
    if initial is None:
        payload, eof = await _read_chunk_threaded(reader, expected)
    else:
        payload, eof = initial, not initial
    if len(payload) == expected:
        return payload
    buffer = bytearray()
    reads = 0
    while True:
        if len(payload) > expected - len(buffer):
            raise MediaUploadError("upload source returned more bytes than requested")
        if eof:
            raise MediaUploadError(f"upload source ended before its measured size of {total} bytes")
        buffer.extend(payload)
        if len(buffer) == expected:
            return bytes(buffer)
        reads += 1
        if reads % _SOURCE_BATCH_CHUNKS == 0:
            await asyncio.sleep(0)
        payload, eof = await _read_chunk_threaded(reader, expected - len(buffer))


def _read_sync_chunks(read: Callable[[int], object], size: int) -> tuple[list[bytes], object]:
    """Coalesce short synchronous reads up to one part, preserving an explicit EOF or awaitable.

    Args:
        read: Synchronous method, possibly returning an awaitable for the event loop to resolve.
        size: Remaining bytes before a part can be sent or a size check must run.
    """
    prefix: list[bytes] = []
    while True:
        result = read(size)
        if inspect.isawaitable(result):
            return prefix, result
        payload = _coerce_chunk(result)
        if len(payload) > size:
            raise MediaUploadError("upload source returned more bytes than requested")
        if not payload or len(payload) == size or len(prefix) == _SOURCE_BATCH_CHUNKS - 1:
            return prefix, payload
        prefix.append(payload)
        size -= len(payload)


async def _read_chunk_threaded(reader: BinaryIO, size: int) -> tuple[bytes, bool]:
    """Read up to one part off the loop and indicate whether the source explicitly signalled EOF.

    Args:
        reader: Normalized binary reader to consume.
        size: Maximum bytes requested from this batch of reads.
    """
    read = reader.read
    if type(reader) is io.BytesIO:
        payload = read(size)
    elif inspect.iscoroutinefunction(read):
        payload = _coerce_chunk(await read(size))
    else:
        prefix, result = await run_io(_read_sync_chunks, read, size)
        payload = _coerce_chunk(await result if inspect.isawaitable(result) else result)
        if prefix:
            prefix.append(payload)
            return b"".join(prefix), not payload
    return payload, not payload


async def _save_part(
    invoke: RawInvoker,
    *,
    file_id: int,
    part_index: int,
    total_parts: int,
    payload: bytes,
    big: bool,
    max_retries: int,
    request_timeout: float | None,
    flood_sleep_threshold: int | None = DEFAULT_UPLOAD_FLOOD_SLEEP_THRESHOLD,
) -> None:
    """Save one part, retrying transient transport errors and short flood waits.

    Eligible flood waits use a separate 16-retry budget. Transient failures and non-true results share ``max_retries``.

    Args:
        invoke: Raw request callable used to save the encoded part.
        file_id: File identifier used in the Telegram save request.
        part_index: Zero-based part index.
        total_parts: Total expected number of parts for big-file requests.
        payload: Exact bytes to save.
        big: Whether to use Telegram's big-file request type.
        max_retries: Retry budget for transient failures and false results.
        request_timeout: Per-request timeout forwarded to the invoker.
        flood_sleep_threshold: Maximum retryable server flood wait in seconds.
    """
    request: object
    if big:
        request = functions.UploadSaveBigFilePart(
            file_id=file_id, file_part=part_index, file_total_parts=total_parts, bytes=payload
        )
    else:
        request = functions.UploadSaveFilePart(file_id=file_id, file_part=part_index, bytes=payload)
    failures = 0
    flood_retries = 0
    while True:
        try:
            record_metric("media.upload.part_requests", 1, attributes={"big": big})
            result = await invoke(request, request_timeout=request_timeout, retry=False, flood_sleep_threshold=0)
        except Exception as exc:
            if not _is_transient_upload_error(exc, flood_sleep_threshold=flood_sleep_threshold):
                raise
            if isinstance(exc, FloodWait):
                # Eligible flood waits consume their separate pacing budget
                flood_retries += 1
                if flood_retries > MAX_FLOOD_RETRIES_PER_PART:
                    record_metric("media.upload.flood_retry_budget_exhausted", 1)
                    raise
                attempt = flood_retries
            else:
                failures += 1
                if failures > max_retries:
                    raise
                attempt = failures
            _emit_part_retry(
                part_index=part_index,
                total_parts=total_parts,
                attempt=attempt,
                max_retries=max_retries,
                big=big,
                error_type=type(exc).__name__,
                flood_wait_seconds=exc.seconds if isinstance(exc, FloodWait) else None,
            )
            await _sleep_before_retry(exc, failures, big=big)
            continue
        if _is_true(result):
            return
        failures += 1
        if failures > max_retries:
            break
        _emit_part_retry(
            part_index=part_index,
            total_parts=total_parts,
            attempt=failures,
            max_retries=max_retries,
            big=big,
            error_type="BoolFalse",
        )
        await _sleep_before_retry(None, failures, big=big)
    raise MediaUploadError(f"Telegram did not accept upload part {part_index}")


async def _sleep_before_retry(exc: Exception | None, attempt: int, *, big: bool) -> None:
    """Apply server flood pacing or exponential transient-error backoff.

    Args:
        exc: Flood error carrying server pacing or another/absent retry cause.
        attempt: One-based transient attempt used for exponential backoff.
        big: Whether retry telemetry is for a big-file upload.
    """
    if isinstance(exc, FloodWait):
        # Use a one-second floor for zero waits and add at most 300 ms jitter to spread retry wakeups
        base = _MIN_FLOOD_SLEEP_S if exc.seconds <= 0 else float(exc.seconds)
        delay = base + random.uniform(0.0, _FLOOD_SLEEP_JITTER_S)  # noqa: S311
    else:
        delay = backoff_delay(attempt)
    record_metric("media.upload.retry_sleep_seconds", delay, unit="s", attributes={"big": big})
    await asyncio.sleep(delay)


async def _cancel_pending(pending: set[asyncio.Future[Any]]) -> None:
    """Cancel and drain in-flight tasks so upload cancellation cannot leak them.

    Args:
        pending: In-flight part tasks to cancel and gather.
    """
    if not pending:
        return
    for task in pending:
        task.cancel()
    settled = asyncio.gather(*pending, return_exceptions=True)
    while not settled.done():
        with suppress(asyncio.CancelledError):
            await asyncio.wait((settled,))
    settled.result()


def _coerce_chunk(chunk: object) -> bytes:
    """Accept supported byte-like chunks and reject all other stream values.

    Args:
        chunk: Reader or iterable item expected to be byte-like or an EOF marker.
    """
    if isinstance(chunk, bytes):
        return chunk
    if chunk is None:
        return b""
    if isinstance(chunk, bytearray | memoryview):
        return bytes(chunk)
    raise TypeError("file sources must yield bytes")


def _has_read(source: object) -> bool:
    """Return whether ``source`` exposes a callable ``read`` method.

    Args:
        source: Candidate upload source.
    """
    return callable(getattr(source, "read", None))


def _is_seekable_reader(source: object) -> bool:
    """Check reader seek/tell capabilities and its optional ``seekable()`` result.

    Args:
        source: Candidate reader whose read/seek/tell capabilities are inspected.
    """
    if not _has_read(source) or not callable(getattr(source, "seek", None)):
        return False
    tell = getattr(source, "tell", None)
    if not callable(tell):
        return False
    seekable = getattr(source, "seekable", None)
    if callable(seekable):
        try:
            return bool(seekable())
        except OSError:
            return False
    return True


def _source_name(source: object) -> str:
    """Derive a portable basename, falling back to Telegram's generic ``file``.

    Args:
        source: Candidate source whose optional ``name`` attribute is inspected.
    """
    name = getattr(source, "name", None)
    if isinstance(name, str) and name:
        return Path(name).name or "file"
    return "file"


def _is_true(result: object) -> bool:
    """Recognize MTProto's two accepted true-result representations.

    Args:
        result: Raw response returned by Telegram's part-save request.
    """
    return result is True or isinstance(result, types.BoolTrue)


def _is_transient_upload_error(
    exc: Exception, *, flood_sleep_threshold: int | None = DEFAULT_UPLOAD_FLOOD_SLEEP_THRESHOLD
) -> bool:
    """Return whether an exception is retryable under the configured flood policy.

    Args:
        exc: Exception raised by a part-save invocation.
        flood_sleep_threshold: Optional largest retryable flood wait in seconds.
    """
    if isinstance(exc, FloodWait):
        # The media layer sleeps for eligible flood waits, including FLOOD_PREMIUM_WAIT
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
    *,
    part_index: int,
    total_parts: int,
    attempt: int,
    max_retries: int,
    big: bool,
    error_type: str,
    flood_wait_seconds: int | None = None,
) -> None:
    """Record structured metrics and an event for one scheduled part retry.

    Args:
        part_index: Zero-based part index being retried.
        total_parts: Total expected upload part count.
        attempt: Retry number within the applicable retry category.
        max_retries: Configured non-flood/false-result retry cap.
        big: Whether telemetry is for a big-file upload.
        error_type: Stable exception or ``BoolFalse`` classification.
        flood_wait_seconds: Server pacing delay when the retry was a flood wait.
    """
    record_metric("media.upload.part_retries", 1, attributes={"big": big, "error_type": error_type})
    fields: dict[str, object] = {
        "outcome": "retry",
        "part_index": part_index,
        "total_parts": total_parts,
        "attempt": attempt,
        "max_retries": max_retries,
        "big": big,
        "error_type": error_type,
    }
    if flood_wait_seconds is not None:
        fields["flood_wait_seconds"] = flood_wait_seconds
        attrs = {"error_type": error_type}
        record_metric("media.upload.flood_waits", 1, attributes=attrs)
        record_metric("media.upload.flood_wait_seconds", flood_wait_seconds, unit="s", attributes=attrs)
    emit_event(_LOGGER, logging.WARNING, "media.upload.part_retry", **fields)


__all__ = [
    "BIG_FILE_THRESHOLD",
    "DEFAULT_CHUNK_SIZE",
    "DEFAULT_UPLOAD_CONCURRENCY",
    "DEFAULT_UPLOAD_FLOOD_SLEEP_THRESHOLD",
    "DEFAULT_UPLOAD_PART_TIMEOUT",
    "FileSource",
    "MediaUploadError",
    "MediaUploadResult",
    "ProgressCallback",
    "RawInvoker",
    "upload_file",
]
