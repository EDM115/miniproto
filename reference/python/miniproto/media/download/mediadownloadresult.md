# miniproto.media.download.MediaDownloadResult

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/download/mediadownloadresult/

## `miniproto.media.download.MediaDownloadResult`

```python
MediaDownloadResult(bytes_downloaded: int, offset: int, destination: Path | BinaryIO | None = None, data: bytes | None = None, raw_location: object | None = None) -> None
```

Completed materialized-download metadata and optional in-memory payload.

**Attributes:**

- **bytes_downloaded** (<code>int</code>) – Bytes committed for this operation, including resumed bytes.
- **offset** (<code>int</code>) – Requested starting byte offset.
- **destination** (<code>Path | BinaryIO | None</code>) – Output path, caller-owned stream or the internal `BytesIO` for an in-memory download.
- **data** (<code>bytes | None</code>) – Downloaded bytes only when the destination was omitted.
- **raw_location** (<code>object | None</code>) – Effective raw location, potentially refreshed after a stale reference.
