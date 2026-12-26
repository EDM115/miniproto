# miniproto.file_id.decode_file_id()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/file_id/decode-file-id/

## `miniproto.file_id.decode_file_id()`

```python
decode_file_id(file_id: str) -> DecodedFileId
```

Decode an `mpf1_` file ID without contacting Telegram.

**Parameters:**

- **file_id** (<code>str</code>) – Local identifier produced by :func:`encode_file_id`.

**Returns:**

- <code>[DecodedFileId](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/decodedfileid.md)</code> – Parsed reusable media fields.

**Raises:**

- <code>ValueError</code> – If the prefix, payload encoding, integer ranges or required fields are invalid, the ID exceeds 64 KiB of text, or its decoded file reference exceeds 16 KiB.
