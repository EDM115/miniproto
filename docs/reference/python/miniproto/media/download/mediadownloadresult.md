---
title: "miniproto.media.download.MediaDownloadResult"
description: "Completed materialized-download metadata and optional in-memory payload."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.media.download.MediaDownloadResult"
source_path: "src/miniproto/media/download.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/download.py#L104"
aliases: ["miniproto.MediaDownloadResult","miniproto.media.MediaDownloadResult"]
module: "miniproto.media.download"
---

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
