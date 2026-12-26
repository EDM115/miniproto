# miniproto.file_id.media_from_file_id()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/file_id/media-from-file-id/

## `miniproto.file_id.media_from_file_id()`

```python
media_from_file_id(file_id: str) -> Media
```

Decode a local file ID into a reusable `Media` value.

**Parameters:**

- **file_id** (<code>str</code>) – Local identifier produced by :func:`encode_file_id`.

**Returns:**

- <code>[Media](https://edm115.github.io/miniproto/reference/python/miniproto/types/media.md)</code> – Media retaining the ID's input location and metadata.

**Raises:**

- <code>ValueError</code> – If `decode_file_id` rejects the identifier.
