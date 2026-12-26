---
title: "miniproto.media.upload.MediaUploadResult"
description: "Upload metadata and the MTProto input-file reference to reuse."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.media.upload.MediaUploadResult"
source_path: "src/miniproto/media/upload.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/upload.py#L63"
aliases: ["miniproto.MediaUploadResult","miniproto.media.MediaUploadResult"]
module: "miniproto.media.upload"
---

## `miniproto.media.upload.MediaUploadResult`

```python
MediaUploadResult(file_id: int, name: str, size: int, parts: int, part_size: int, big: bool, input_file: types.InputFile | types.InputFileBig, md5_checksum: str | None = None) -> None
```

Upload metadata and the MTProto input-file reference to reuse.

**Attributes:**

- **file_id** (<code>int</code>) – Generated ID or `int(file_id)` supplied by the caller, including zero.
- **name** (<code>str</code>) – File name sent to Telegram.
- **size** (<code>int</code>) – Number of uploaded bytes, determined at EOF for streamed uploads.
- **parts** (<code>int</code>) – Part count in the returned input-file reference.
- **part_size** (<code>int</code>) – Final part size in bytes, a KiB-aligned divisor of 512 KiB.
- **big** (<code>bool</code>) – Whether the file was streamed or the measured source size exceeds 10 MiB.
- **input_file** (<code>InputFile | InputFileBig</code>) – Matching Telegram small or big input-file reference.
- **md5_checksum** (<code>str | None</code>) – Small-file MD5 of uploaded bytes, otherwise `None`.
