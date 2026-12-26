# miniproto.file_id.try_encode_file_id()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/file_id/try-encode-file-id/

## `miniproto.file_id.try_encode_file_id()`

```python
try_encode_file_id(media: Media | object | None) -> str | None
```

Best-effort variant of :func:`encode_file_id`.

**Parameters:**

- **media** (<code>[Media](https://edm115.github.io/miniproto/reference/python/miniproto/types/media.md) | object | None</code>) – Candidate media or `None`.

**Returns:**

- <code>str | None</code> – The encoded local ID or `None` for absent media or a `TypeError`/`ValueError` during encoding.
