"""Telegram CDN retrieval, AES-CTR decryption and ``FileHash``-bounded integrity checks.

The module accepts and returns immutable ``bytes``. It does not zeroize ciphertext, plaintext, redirect keys, IVs or temporary counter buffers. Callers that require memory sanitization must manage process and buffer lifetimes.
"""

from __future__ import annotations

import hashlib
from bisect import bisect_left, bisect_right
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
from heapq import merge

from miniproto.crypto.mtproto import media_ctr_crypt
from miniproto.observability import record_metric
from miniproto.raw import functions, types

CDN_HASH_BLOCK_SIZE = 128 * 1024
_MAX_REUPLOADS = 3
_MAX_CACHED_HASHES = 65536
_MIB = 1024 * 1024
_ALIGNMENT = 4096
_CTR_LIMIT = 16 * (1 << 32)


class CdnError(RuntimeError):
    """Base exception for unsupported CDN responses and integrity failures."""


class CdnIntegrityError(CdnError):
    """Raised when a CDN range lacks valid ``FileHash`` coverage or verification fails.

    This includes missing hash metadata, non-positive ``FileHash.limit``, responses shorter than a declared hash interval, SHA-256 mismatches and intervals exceeding the local one-MiB limit. Each declared limit determines the exact number of decrypted bytes to hash.
    """


type RawInvoker = Callable[..., Awaitable[object]]


class _CdnHashIndex:
    """Keep ordered, non-overlapping origin metadata shared by all parts of one redirect."""

    def __init__(self) -> None:
        """Start with no authenticated intervals."""
        self.by_offset: dict[int, types.FileHash] = {}
        self.offsets: list[int] = []
        self.verified_tail: tuple[int, bytes] | None = None
        self.observed_end = 0

    def remember(self, received: object) -> None:
        """Merge a bounded batch only after validating it against itself and earlier responses.

        Args:
            received: Hash vector from the origin redirect, reupload or hash lookup.
        """
        if not isinstance(received, tuple | list):
            raise CdnIntegrityError("invalid CDN file hash response")
        if len(received) > _MAX_CACHED_HASHES:
            raise CdnIntegrityError("CDN hash metadata limit exceeded")
        pending: dict[int, types.FileHash] = {}
        for item in received:
            if not isinstance(item, types.FileHash) or type(item.offset) is not int or type(item.limit) is not int:
                raise CdnIntegrityError("invalid CDN file hash metadata")
            if (
                item.offset < 0
                or not 0 < item.limit <= _MIB
                or item.offset + item.limit > _CTR_LIMIT
                or not isinstance(item.hash, bytes)
                or len(item.hash) != 32
            ):
                raise CdnIntegrityError(f"invalid CDN file hash at offset {item.offset}")
            previous = self.by_offset.get(item.offset) or pending.get(item.offset)
            if previous is not None:
                if previous.limit != item.limit or previous.hash != item.hash:
                    raise CdnIntegrityError(f"contradictory CDN file hashes at offset {item.offset}")
                continue
            if len(self.by_offset) + len(pending) >= _MAX_CACHED_HASHES:
                raise CdnIntegrityError("CDN hash metadata limit exceeded")
            pending[item.offset] = item
        if not pending:
            return
        starts = sorted(pending)
        previous_end = 0
        for start in starts:
            end = start + pending[start].limit
            index = bisect_left(self.offsets, start)
            if index:
                left = self.by_offset[self.offsets[index - 1]]
                previous_end = max(previous_end, left.offset + left.limit)
            if start < previous_end or (index < len(self.offsets) and end > self.offsets[index]):
                raise CdnIntegrityError(f"overlapping CDN file hashes at offset {start}")
            previous_end = end
        if not self.offsets or self.offsets[-1] < starts[0]:
            self.offsets.extend(starts)
        else:
            self.offsets = list(merge(self.offsets, starts))
        self.by_offset.update(pending)

    def covering(self, offset: int) -> types.FileHash | None:
        """Find the hash covering one offset, including a partial first interval.

        Args:
            offset: File position whose bytes need verification.
        """
        exact = self.by_offset.get(offset)
        if exact is not None:
            return exact
        index = bisect_right(self.offsets, offset)
        if not index:
            return None
        item = self.by_offset[self.offsets[index - 1]]
        return item if offset < item.offset + item.limit else None

    @property
    def end(self) -> int:
        """Return the largest exclusive byte offset authenticated by the origin."""
        if not self.offsets:
            return 0
        last = self.by_offset[self.offsets[-1]]
        return last.offset + last.limit


@dataclass(frozen=True, slots=True)
class CdnRedirect:
    """Metadata supplied by Telegram when it redirects a file to its CDN.

    Attributes:
        dc_id: CDN data-center identifier.
        file_token: Opaque bearer token for CDN file, hash and reupload requests.
        encryption_key: Expected 32-byte AES-CTR key, validated at decryption, retained as immutable bytes without zeroization.
        encryption_iv: Expected 16-byte IV, validated at decryption. Its first 12 bytes form the counter prefix, the file block offset replaces its final four bytes. Retained without zeroization.
        file_hashes: Hash metadata supplied with the redirect.
        raw: Original raw Telegram redirect object.
        _hashes: Transfer-scoped origin hashes and at most one verified plaintext remainder for adjacent requests.
    """

    dc_id: int
    file_token: bytes = field(repr=False)
    encryption_key: bytes = field(repr=False)
    encryption_iv: bytes = field(repr=False)
    file_hashes: tuple[object, ...]
    raw: types.UploadFileCdnRedirect = field(repr=False)
    _hashes: _CdnHashIndex = field(init=False, repr=False, compare=False)

    def __post_init__(self) -> None:
        """Index origin-provided metadata once for all ranges of the transfer."""
        hashes = _CdnHashIndex()
        hashes.remember(self.file_hashes)
        object.__setattr__(self, "_hashes", hashes)


async def get_cdn_file_part(
    origin_invoke: RawInvoker,
    cdn_invoke: RawInvoker,
    redirect: CdnRedirect,
    *,
    offset: int,
    limit: int,
    request_timeout: float | None = None,
    confirm_eof: bool = False,
    target_end: int | None = None,
) -> bytes:
    """Fetch, decrypt and hash-verify one CDN file range.

    Args:
        origin_invoke: Async master-DC invoker used for hashes and reupload authorization.
        cdn_invoke: Async CDN-DC invoker used only for ``upload.getCdnFile``.
        redirect: CDN credentials and encryption metadata returned by Telegram.
        offset: Byte offset of the requested range and CTR stream.
        limit: Maximum plaintext bytes to return, up to one MiB. Retrieval covers complete hash intervals and can overfetch aligned ciphertext ranges.
        request_timeout: Optional per-RPC timeout in seconds.
        confirm_eof: Require an empty aligned CDN reply after the final origin hash for an unknown-size stream.
        target_end: Exclusive end of a finite transfer. A short reply before this point must have further authenticated coverage. Continuing transfers can retain the verified remainder of one hash interval for adjacent parts.

    Returns:
        The requested slice of complete SHA-256-verified plaintext intervals, at most ``limit`` bytes.

    Raises:
        ValueError: The requested bounds are invalid, or redirect key/IV lengths or the CTR offset violate decryption constraints.
        CdnIntegrityError: The range lacks complete valid hash coverage, its digest mismatches or a hash interval exceeds one MiB.
        CdnError: Telegram returns an unsupported CDN response.
        asyncio.CancelledError: The caller cancels the awaited transfer.
    """
    if offset < 0 or not 0 < limit <= _MIB:
        raise ValueError("CDN offset must be non-negative and limit must be between 1 byte and 1 MiB")
    requested_end = offset + limit
    if requested_end > _CTR_LIMIT or (target_end is not None and not 0 <= target_end <= _CTR_LIMIT):
        raise ValueError("CDN range exceeds the 32-bit counter range")
    required_end = offset if target_end is None else min(target_end, requested_end)
    retain_tail = confirm_eof or (target_end is not None and requested_end < target_end)
    hashes = redirect._hashes
    cursor = offset
    chunks: list[bytes] = []
    if hashes.verified_tail is not None:
        start, data = hashes.verified_tail
        end = start + len(data)
        if start <= offset < end:
            if requested_end >= end:
                hashes.verified_tail = None
            if requested_end <= end or (not confirm_eof and target_end is not None and offset < target_end <= end):
                return data[offset - start : requested_end - start]
            chunks.append(data[offset - start :])
            cursor = end
        del data
    plaintext = b""
    view = memoryview(plaintext)
    verified_start = cursor
    wire_offset = 0
    wire_end = 0
    short_read_end = None
    left_tail = b""
    while cursor < requested_end:
        file_hash = hashes.covering(cursor)
        if file_hash is None:
            fetched = await origin_invoke(
                functions.UploadGetCdnFileHashes(file_token=redirect.file_token, offset=cursor),
                request_timeout=request_timeout,
                retry=True,
            )
            record_metric("media.cdn.hash_fetches", 1)
            hashes.remember(fetched)
            file_hash = hashes.covering(cursor)
        if file_hash is None:
            if cursor and cursor >= required_end and hashes.end == cursor and hashes.observed_end <= cursor:
                # Only request an EOF probe after the origin has no more hashes for this file
                aligned = (
                    ((cursor + _ALIGNMENT - 1) // _ALIGNMENT * _ALIGNMENT)
                    if confirm_eof
                    else cursor - cursor % _ALIGNMENT
                )
                probe = await _cdn_ciphertext(origin_invoke, cdn_invoke, redirect, aligned, _ALIGNMENT, request_timeout)
                if len(probe) == max(0, cursor - aligned) and hashes.end == cursor and hashes.observed_end <= cursor:
                    break
            raise CdnIntegrityError(f"no CDN file hash covers offset {cursor}")
        hash_offset = file_hash.offset
        hash_end = hash_offset + file_hash.limit
        digest = None
        if not (wire_offset <= hash_offset and hash_end <= wire_end):
            if cursor > verified_start:
                # Keep only verified bytes when the next hash needs a different wire range
                chunks.append(plaintext[verified_start - wire_offset : cursor - wire_offset])
                verified_start = cursor
            boundary = (hash_offset // _MIB + 1) * _MIB
            if hash_end > boundary:
                # Only wire requests must stay inside one MiB, hash both fragments before returning either slice
                if wire_offset > hash_offset or wire_end != boundary:
                    view.release()
                    plaintext = b""
                    wire_offset, plaintext, _ = await _cdn_window(
                        origin_invoke, cdn_invoke, redirect, hash_offset, boundary, boundary, request_timeout
                    )
                    view = memoryview(plaintext)
                digest = hashlib.sha256(view[hash_offset - wire_offset :])
                if cursor < boundary:
                    verified_start = min(requested_end, boundary)
                    chunks.append(plaintext[cursor - wire_offset : verified_start - wire_offset])
                    if retain_tail and requested_end < boundary:
                        left_tail = plaintext[requested_end - wire_offset :]
                hash_offset = boundary
            view.release()
            plaintext = b""
            wire_offset, plaintext, short_read_end = await _cdn_window(
                origin_invoke, cdn_invoke, redirect, hash_offset, hash_end, requested_end, request_timeout
            )
            view = memoryview(plaintext)
            wire_end = wire_offset + len(plaintext)
        if digest is None:
            digest = hashlib.sha256(view[hash_offset - wire_offset : hash_end - wire_offset])
        else:
            digest.update(view[hash_offset - wire_offset : hash_end - wire_offset])
        if digest.digest() != file_hash.hash:
            record_metric("media.cdn.hash_mismatches", 1)
            raise CdnIntegrityError(f"CDN block SHA-256 mismatch at offset {file_hash.offset}")
        record_metric("media.cdn.blocks_verified", 1)
        cursor = min(hash_end, requested_end)
        if retain_tail and cursor < hash_end:
            # Retain only the authenticated remainder, never any unverified wire padding
            hashes.verified_tail = (
                cursor,
                left_tail + plaintext[max(0, cursor - wire_offset) : hash_end - wire_offset],
            )
        if not confirm_eof and short_read_end is not None and cursor >= short_read_end and cursor >= required_end and cursor == hashes.end:  # fmt: skip
            break
    tail = plaintext[verified_start - wire_offset : cursor - wire_offset] if cursor > verified_start else b""
    if not chunks:
        return tail
    chunks.append(tail)
    return b"".join(chunks)


async def _cdn_ciphertext(
    origin_invoke: RawInvoker,
    cdn_invoke: RawInvoker,
    redirect: CdnRedirect,
    wire_offset: int,
    wire_limit: int,
    request_timeout: float | None,
) -> bytes:
    """Retrieve one aligned ciphertext range and authorize bounded reuploads at the origin.

    Args:
        origin_invoke: Invoker for reupload authorizations.
        cdn_invoke: CDN-only data request invoker.
        redirect: Transfer credentials and shared origin hash metadata.
        wire_offset: Aligned offset for the ciphertext request.
        wire_limit: Legal ciphertext request size.
        request_timeout: Optional per-request timeout in seconds.
    """
    for attempt in range(_MAX_REUPLOADS + 1):
        result = await cdn_invoke(
            functions.UploadGetCdnFile(file_token=redirect.file_token, offset=wire_offset, limit=wire_limit),
            request_timeout=request_timeout,
            dc_id=redirect.dc_id,
        )
        if not isinstance(result, types.UploadCdnFileReuploadNeeded):
            break
        if attempt == _MAX_REUPLOADS:
            raise CdnError("CDN reupload retry limit exceeded")
        updated = await origin_invoke(
            functions.UploadReuploadCdnFile(file_token=redirect.file_token, request_token=result.request_token),
            request_timeout=request_timeout,
            retry=True,
        )
        redirect._hashes.remember(updated)
    if not isinstance(result, types.UploadCdnFile):
        raise CdnError(f"unsupported CDN file response: {type(result).__name__}")
    if len(result.bytes) > wire_limit:
        raise CdnIntegrityError("oversized CDN response")
    return result.bytes


async def verify_cdn_part(
    invoke: RawInvoker,
    redirect: CdnRedirect,
    *,
    offset: int,
    data: bytes,
    known_hashes: dict[int, types.FileHash] | None = None,
    request_timeout: float | None = None,
) -> None:
    """Verify a decrypted CDN chunk against complete declared SHA-256 hash intervals.

    Args:
        invoke: Async raw-RPC invoker used to request missing CDN hash metadata.
        redirect: CDN token and redirect-provided hash metadata for this file.
        offset: File offset of the first byte in ``data``.
        data: Decrypted bytes beginning at a hash interval's exact offset, bytes are not zeroized.
        known_hashes: Optional mutable cache of origin hashes for this file. Conflicts with the redirect's transfer-scoped index are rejected.
        request_timeout: Optional per-RPC timeout in seconds for missing hash fetches.

    Raises:
        CdnIntegrityError: The range exceeds the CTR address space, any byte lacks a complete declared hash interval, hash metadata is invalid or a SHA-256 digest mismatches.
        asyncio.CancelledError: The awaited metadata request is cancelled.

    Missing metadata is fetched from the master DC with ``upload.getCdnFileHashes``. ``data`` must contain complete consecutive hash intervals, each starting at the declared ``FileHash.offset`` and containing exactly ``FileHash.limit`` bytes. This helper does not retrieve missing plaintext for partial intervals.
    """
    if offset < 0 or offset + len(data) > _CTR_LIMIT:
        raise CdnIntegrityError("invalid CDN verification range")
    if not data:
        return
    hashes = redirect._hashes
    if known_hashes is not None:
        if len(known_hashes) > _MAX_CACHED_HASHES or any(
            not isinstance(item, types.FileHash) or start != item.offset for start, item in known_hashes.items()
        ):
            raise CdnIntegrityError("invalid CDN file hash cache")
        # Borrowed metadata may supplement the origin index but must never override or mutate it
        hashes = _CdnHashIndex()
        hashes.by_offset = redirect._hashes.by_offset.copy()
        hashes.offsets = redirect._hashes.offsets.copy()
        hashes.remember(tuple(known_hashes.values()))
    view = memoryview(data)
    position = 0
    while position < len(data):
        block_offset = offset + position
        file_hash = hashes.by_offset.get(block_offset)
        if file_hash is None:
            fetched = await invoke(
                functions.UploadGetCdnFileHashes(file_token=redirect.file_token, offset=block_offset),
                request_timeout=request_timeout,
                retry=True,
            )
            record_metric("media.cdn.hash_fetches", 1)
            hashes.remember(fetched)
            if known_hashes is not None:
                known_hashes.update(hashes.by_offset)
            file_hash = hashes.by_offset.get(block_offset)
        if file_hash is None:
            raise CdnIntegrityError(f"no CDN file hash covers offset {block_offset}")
        hash_limit = file_hash.limit
        block = view[position : position + hash_limit]
        if len(block) != hash_limit:
            raise CdnIntegrityError(
                f"CDN chunk at offset {block_offset} is not verifiable: got {len(block)} of {hash_limit} hashed bytes"
            )
        if hashlib.sha256(block).digest() != file_hash.hash:
            record_metric("media.cdn.hash_mismatches", 1)
            raise CdnIntegrityError(f"CDN block SHA-256 mismatch at offset {block_offset}")
        record_metric("media.cdn.blocks_verified", 1)
        position += hash_limit


def cdn_redirect_from_raw(result: object) -> CdnRedirect | None:
    """Convert a raw CDN redirect response to stable transfer metadata.

    Args:
        result: Raw result returned by ``upload.getFile``.

    Returns:
        A :class:`CdnRedirect` for a CDN redirect, otherwise ``None``.
    """
    if not isinstance(result, types.UploadFileCdnRedirect):
        return None
    return CdnRedirect(
        dc_id=result.dc_id,
        file_token=result.file_token,
        encryption_key=result.encryption_key,
        encryption_iv=result.encryption_iv,
        file_hashes=tuple(result.file_hashes),
        raw=result,
    )


def decrypt_cdn_chunk(data: bytes, *, key: bytes, iv: bytes, offset: int = 0) -> bytes:
    """Decrypt a CDN ciphertext range with the counter aligned to its file offset.

    Args:
        data: Ciphertext bytes for a contiguous CDN response, immutable buffers are not zeroized.
        key: Exactly 32 bytes of AES key material, immutable buffers are not zeroized.
        iv: Exactly 16 bytes, the first 12 form the counter prefix and the final four are replaced with ``offset // 16``. Immutable buffers are not zeroized.
        offset: Non-negative file byte offset of ``data``, defaults to ``0``, its block index must fit in 32 bits.

    Returns:
        Plaintext bytes of the same length as ``data``.

    Raises:
        ValueError: ``key``, ``iv`` or ``offset`` violates CDN cryptographic constraints.
    """
    if len(key) != 32:
        raise ValueError("CDN encryption key must be 32 bytes")
    if len(iv) != 16:
        raise ValueError("CDN encryption IV must be 16 bytes")
    if offset < 0:
        raise ValueError("CDN offset must not be negative")
    block_offset, byte_offset = divmod(offset, 16)
    if block_offset > 0xFFFFFFFF or offset + len(data) > _CTR_LIMIT:
        raise ValueError("CDN offset exceeds the 32-bit counter range")
    counter_iv = iv[:12] + block_offset.to_bytes(4, "big")
    if byte_offset:
        return media_ctr_crypt(b"\x00" * byte_offset + data, key, counter_iv)[byte_offset:]
    return media_ctr_crypt(data, key, counter_iv)


def _aligned_hash_range(start: int, end: int) -> tuple[int, int]:
    """Cover the first one-MiB segment of a hash with a single legal non-precise request.

    Args:
        start: First byte required for verification.
        end: Exclusive end of the bytes needed for this hash.
    """
    boundary = (start // _MIB + 1) * _MIB
    wire_offset = start - start % _ALIGNMENT
    wire_limit = max(_ALIGNMENT, 1 << (min(end, boundary) - wire_offset - 1).bit_length())
    # A non-power-of-two hash ending at a boundary may require an earlier aligned start
    return min(wire_offset, boundary - wire_limit), wire_limit


async def _cdn_window(
    origin_invoke: RawInvoker,
    cdn_invoke: RawInvoker,
    redirect: CdnRedirect,
    start: int,
    end: int,
    requested_end: int,
    request_timeout: float | None,
) -> tuple[int, bytes, int | None]:
    """Read one aligned window covering a hash fragment and batch nearby intervals when possible.

    Args:
        origin_invoke: Origin invoker for reupload authorizations.
        cdn_invoke: CDN-only invoker for ciphertext.
        redirect: Credentials and encryption metadata supplied by the origin.
        start: First byte required for this fragment.
        end: Exclusive end of the fragment in the same one-MiB segment.
        requested_end: Exclusive target for batching additional intervals.
        request_timeout: Optional per-request timeout in seconds.

    Returns:
        The wire offset, unverified plaintext and exclusive end of a short read, if any.
    """
    wire_offset, wire_limit = _aligned_hash_range(start, end)
    if requested_end > wire_offset + wire_limit:
        room = _MIB - (wire_offset % _MIB)
        desired = min(requested_end - wire_offset, room)
        wire_limit = min(1 << (desired - 1).bit_length(), 1 << (room.bit_length() - 1))
    ciphertext = await _cdn_ciphertext(origin_invoke, cdn_invoke, redirect, wire_offset, wire_limit, request_timeout)
    wire_end = wire_offset + len(ciphertext)
    if wire_end < end:
        raise CdnIntegrityError(
            f"CDN chunk at offset {start} is not verifiable: got {max(0, wire_end - start)} of {end - start} hashed bytes"
        )
    # A later EOF probe cannot erase evidence of bytes seen past the last authenticated interval
    if wire_end > redirect._hashes.observed_end:
        redirect._hashes.observed_end = wire_end
    plaintext = decrypt_cdn_chunk(
        ciphertext, key=redirect.encryption_key, iv=redirect.encryption_iv, offset=wire_offset
    )
    return wire_offset, plaintext, wire_end if len(ciphertext) < wire_limit else None


__all__ = [
    "CDN_HASH_BLOCK_SIZE",
    "CdnError",
    "CdnIntegrityError",
    "CdnRedirect",
    "cdn_redirect_from_raw",
    "decrypt_cdn_chunk",
    "get_cdn_file_part",
    "verify_cdn_part",
]
