# miniproto.media

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/

## `miniproto.media`

Public download, upload, CDN decryption and range-cache APIs.

## Classes

- [`CdnError`](https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/cdnerror.md) — Base exception for unsupported CDN responses and integrity failures.
- [`CdnIntegrityError`](https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/cdnintegrityerror.md) — Raised when a CDN range lacks valid `FileHash` coverage or verification fails.
- [`CdnRedirect`](https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/cdnredirect.md) — Metadata supplied by Telegram when it redirects a file to its CDN.
- [`DownloadRangeCache`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/downloadrangecache.md) — Async LRU cache that shares exact media-range fetches and limits background prefetch tasks.
- [`MediaDownloadError`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/mediadownloaderror.md) — Raised when a requested media range cannot be downloaded or materialized.
- [`MediaDownloadResult`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/mediadownloadresult.md) — Completed materialized-download metadata and optional in-memory payload.
- [`MediaIntegrityError`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/mediaintegrityerror.md) — Raised when declared file hashes or download-range invariants are violated.
- [`MediaBudget`](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediabudget.md) — Share a ceiling on in-flight media request bytes across clients on one event loop.
- [`MediaUploadError`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/mediauploaderror.md) — Raised for invalid part counts, incomplete sources or spools, and exhausted save failures.
- [`MediaUploadResult`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/mediauploadresult.md) — Upload metadata and the MTProto input-file reference to reuse.

## Functions

- [`decrypt_cdn_chunk()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/decrypt-cdn-chunk.md) — Decrypt a CDN ciphertext range with the counter aligned to its file offset.
- [`download_file()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/download-file.md) — Download media into memory, a path or a caller-owned binary stream.
- [`download_location_from_media()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/download-location-from-media.md) — Resolve a media model, raw Telegram object, file ID or input location for download.
- [`download_media()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/download-media.md) — Resolve media and materialize it through :func:`download_file`.
- [`iter_download()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/iter-download.md) — Stream a media range in order through a bounded window of part requests.
- [`iter_download_media()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/iter-download-media.md) — Resolve a supported media object and stream it through :func:`iter_download`.
- [`media_from_raw()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/media-from-raw.md) — Normalize supported raw Telegram media shapes into a :class:`Media` record.
- [`upload_file()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/upload-file.md) — Upload a source as MTProto file parts and return its input-file handle.

## Types and constants

- [`DEFAULT_DOWNLOAD_CONCURRENCY`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/default-download-concurrency.md) — Public attribute `miniproto.media.download.DEFAULT_DOWNLOAD_CONCURRENCY`.
- [`DEFAULT_DOWNLOAD_IN_FLIGHT_BYTES`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/default-download-in-flight-bytes.md) — Public attribute `miniproto.media.download.DEFAULT_DOWNLOAD_IN_FLIGHT_BYTES`.
- [`DEFAULT_DOWNLOAD_PART_SIZE`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/default-download-part-size.md) — Public attribute `miniproto.media.download.DEFAULT_DOWNLOAD_PART_SIZE`.
- [`DEFAULT_RANGE_CACHE_BYTES`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/default-range-cache-bytes.md) — Public attribute `miniproto.media.download.DEFAULT_RANGE_CACHE_BYTES`.
- [`Destination`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/destination.md) — Public type alias `miniproto.media.download.Destination`.
- [`MAX_DOWNLOAD_CHUNK_SIZE`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/max-download-chunk-size.md) — Public attribute `miniproto.media.download.MAX_DOWNLOAD_CHUNK_SIZE`.
- [`BIG_FILE_THRESHOLD`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/big-file-threshold.md) — Public attribute `miniproto.media.upload.BIG_FILE_THRESHOLD`.
- [`DEFAULT_CHUNK_SIZE`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/default-chunk-size.md) — Public attribute `miniproto.media.upload.DEFAULT_CHUNK_SIZE`.
- [`FileSource`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/filesource.md) — Public type alias `miniproto.media.upload.FileSource`.
- [`ProgressCallback`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/progresscallback.md) — Public type alias `miniproto.media.upload.ProgressCallback`.
