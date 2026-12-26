# miniproto.media.upload

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/

## `miniproto.media.upload`

Upload sources as concurrent Telegram file parts with bounded read-ahead.

## Types and constants

- [`DEFAULT_CHUNK_SIZE`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/default-chunk-size.md) — Public attribute `miniproto.media.upload.DEFAULT_CHUNK_SIZE`.
- [`BIG_FILE_THRESHOLD`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/big-file-threshold.md) — Public attribute `miniproto.media.upload.BIG_FILE_THRESHOLD`.
- [`DEFAULT_UPLOAD_FLOOD_SLEEP_THRESHOLD`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/default-upload-flood-sleep-threshold.md) — Public attribute `miniproto.media.upload.DEFAULT_UPLOAD_FLOOD_SLEEP_THRESHOLD`.
- [`DEFAULT_UPLOAD_PART_TIMEOUT`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/default-upload-part-timeout.md) — Public attribute `miniproto.media.upload.DEFAULT_UPLOAD_PART_TIMEOUT`.
- [`DEFAULT_UPLOAD_CONCURRENCY`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/default-upload-concurrency.md) — Public attribute `miniproto.media.upload.DEFAULT_UPLOAD_CONCURRENCY`.
- [`ProgressCallback`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/progresscallback.md) — Public type alias `miniproto.media.upload.ProgressCallback`.
- [`FileSource`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/filesource.md) — Public type alias `miniproto.media.upload.FileSource`.
- [`RawInvoker`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/rawinvoker.md) — Public type alias `miniproto.media.upload.RawInvoker`.

## Classes

- [`MediaUploadError`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/mediauploaderror.md) — Raised for invalid part counts, incomplete sources or spools, and exhausted save failures.
- [`MediaUploadResult`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/mediauploadresult.md) — Upload metadata and the MTProto input-file reference to reuse.

## Functions

- [`upload_file()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/upload-file.md) — Upload a source as MTProto file parts and return its input-file handle.
