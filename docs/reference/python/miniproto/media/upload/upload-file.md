---
title: "miniproto.media.upload.upload_file"
description: "Upload a source as MTProto file parts and return its input-file handle."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.media.upload.upload_file"
source_path: "src/miniproto/media/upload.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/upload.py#L218"
aliases: ["miniproto.media.upload_file"]
module: "miniproto.media.upload"
---

## `miniproto.media.upload.upload_file()`

```python
upload_file(invoke: RawInvoker, source: FileSource, *, file_name: str | None = None, part_size: int = DEFAULT_CHUNK_SIZE, concurrency: int = DEFAULT_UPLOAD_CONCURRENCY, progress: ProgressCallback | None = None, file_id: int | None = None, max_retries: int = 2, max_buffer_size: int | None = None, request_timeout: float | None = None, flood_sleep_threshold: int | None = DEFAULT_UPLOAD_FLOOD_SLEEP_THRESHOLD, max_file_parts: int | None = 4000, streaming: bool = False, _replay: _UploadReplay | None = None) -> MediaUploadResult
```

Upload a source as MTProto file parts and return its input-file handle.

**Parameters:**

- **invoke** (<code>[RawInvoker](/reference/python/miniproto/media/upload/rawinvoker/)</code>) – Raw request callable used to save each part.
- **source** (<code>[FileSource](/reference/python/miniproto/media/upload/filesource/)</code>) – Path, bytes, readable stream or synchronous/asynchronous byte iterable. This function opens paths and leaves caller-owned readers open. Blocking reads and synchronous iteration run in worker threads.
- **file_name** (<code>str | None</code>) – Optional override for the Telegram file name.
- **part_size** (<code>int</code>) – KiB-aligned divisor of 512 KiB, in bytes, defaults to 512 KiB. The function increases it when needed to meet `max_file_parts`.
- **concurrency** (<code>int</code>) – Maximum active save tasks, defaults to eight. Regular file readers can queue up to `max(2, concurrency)` more parts. In-memory buffers and streamed sources avoid that queue.
- **progress** (<code>[ProgressCallback](/reference/python/miniproto/media/upload/progresscallback/) | None</code>) – Optional callback receiving `(completed_bytes, total_bytes)` after accepted parts, serialized in completion order. While an asynchronous callback is pending, completed parts accumulate into its next byte count.
- **file_id** (<code>int | None</code>) – Optional ID converted with `int` and used verbatim, including zero. Absent IDs are generated non-zero.
- **max_retries** (<code>int</code>) – Shared retry budget per part for transient non-flood failures and non-true save results, defaults to two.
- **max_buffer_size** (<code>int | None</code>) – Optional validation threshold for the initial `part_size * concurrency`. It does not cap queued payloads or account for later part-size growth.
- **request_timeout** (<code>float | None</code>) – Per-part timeout in seconds, `None` selects 45 seconds.
- **flood_sleep_threshold** (<code>int | None</code>) – Largest retryable server flood wait in seconds, defaults to 30, `None` disables flood retries. Each part allows up to 16 eligible flood retries outside `max_retries`.
- **max_file_parts** (<code>int | None</code>) – Maximum part count, defaults to 4000, `None` disables the cap. Parts grow to the next supported size up to 512 KiB when needed. Unknown-length sources cannot spool more than this count times 512 KiB.
- **streaming** (<code>bool</code>) – Send document parts as they become available with `upload.saveBigFilePart`, without spooling or changing the requested part size. Progress totals are `None` until EOF. This always returns `InputFileBig` and cannot be used with `InputMediaUploadedPhoto`.
- **_replay** (<code>_UploadReplay | None</code>) – Internal lifetime owner for missing-part recovery during the final send. Streaming sources never retain data for recovery.

**Returns:**

- <code>[MediaUploadResult](/reference/python/miniproto/media/upload/mediauploadresult/)</code> – The completed file metadata and a matching `InputFile` or `InputFileBig`.

**Raises:**

- <code>ValueError</code> – If options are invalid or the normalized source is empty.
- <code>TypeError</code> – If a streamed source yields an unsupported chunk type.
- <code>[MediaUploadError](/reference/python/miniproto/media/upload/mediauploaderror/)</code> – If part-count constraints cannot be met, the source or spool is incomplete or Telegram rejects a part.
- <code>CancelledError</code> – The upload is cancelled, active producer and part tasks are cancelled and joined once part-transfer execution has started.

The small-file checksum covers all uploaded bytes. Short nonempty reads are combined into complete parts, with a partial final part when needed. An EOF before the measured length fails the upload. Seekable readers start at their initial offset and remain at their final read position. By default, one-shot streams and iterables are consumed into an owned temporary spool before any part is sent. Cleanup closes the spool on success, setup or transfer failure, or cancellation, preserving an existing failure if spool closure also fails. With `streaming=True`, exceeding the fixed part cap can fail after earlier parts were sent.
