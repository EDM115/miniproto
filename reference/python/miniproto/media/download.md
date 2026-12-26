# miniproto.media.download

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/download/

## `miniproto.media.download`

Download ordered Telegram media ranges with retries, hash checks and range caching.

## Types and constants

- [`Destination`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/destination.md) — Public type alias `miniproto.media.download.Destination`.
- [`MAX_DOWNLOAD_CHUNK_SIZE`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/max-download-chunk-size.md) — Public attribute `miniproto.media.download.MAX_DOWNLOAD_CHUNK_SIZE`.
- [`DEFAULT_DOWNLOAD_PART_SIZE`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/default-download-part-size.md) — Public attribute `miniproto.media.download.DEFAULT_DOWNLOAD_PART_SIZE`.
- [`DEFAULT_DOWNLOAD_CONCURRENCY`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/default-download-concurrency.md) — Public attribute `miniproto.media.download.DEFAULT_DOWNLOAD_CONCURRENCY`.
- [`DEFAULT_DOWNLOAD_IN_FLIGHT_BYTES`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/default-download-in-flight-bytes.md) — Public attribute `miniproto.media.download.DEFAULT_DOWNLOAD_IN_FLIGHT_BYTES`.
- [`DEFAULT_RANGE_CACHE_BYTES`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/default-range-cache-bytes.md) — Public attribute `miniproto.media.download.DEFAULT_RANGE_CACHE_BYTES`.

## Classes

- [`MediaDownloadError`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/mediadownloaderror.md) — Raised when a requested media range cannot be downloaded or materialized.
- [`MediaIntegrityError`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/mediaintegrityerror.md) — Raised when declared file hashes or download-range invariants are violated.
- [`MediaDownloadResult`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/mediadownloadresult.md) — Completed materialized-download metadata and optional in-memory payload.
- [`DownloadRangeCache`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/downloadrangecache.md) — Async LRU cache that shares exact media-range fetches and limits background prefetch tasks.

## Functions

- [`iter_download()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/iter-download.md) — Stream a media range in order through a bounded window of part requests.
- [`download_file()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/download-file.md) — Download media into memory, a path or a caller-owned binary stream.
- [`iter_download_media()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/iter-download-media.md) — Resolve a supported media object and stream it through :func:`iter_download`.
- [`download_media()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/download-media.md) — Resolve media and materialize it through :func:`download_file`.
- [`download_location_from_media()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/download-location-from-media.md) — Resolve a media model, raw Telegram object, file ID or input location for download.
- [`media_from_raw()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/media-from-raw.md) — Normalize supported raw Telegram media shapes into a :class:`Media` record.
