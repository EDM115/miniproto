# miniproto.file_id.input_media_from_file_id()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/file_id/input-media-from-file-id/

## `miniproto.file_id.input_media_from_file_id()`

```python
input_media_from_file_id(file_id: str, *, spoiler: bool = False, ttl_seconds: int | None = None, video_cover: object | None = None, video_timestamp: int | None = None) -> object
```

Decode a file ID into Telegram input media.

**Parameters:**

- **file_id** (<code>str</code>) – Local identifier produced by :func:`encode_file_id`.
- **spoiler** (<code>bool</code>) – Request spoiler presentation, defaulting to `False`.
- **ttl_seconds** (<code>int | None</code>) – Optional self-destruct timer.
- **video_cover** (<code>object | None</code>) – Optional cover input for document media, ignored for photo IDs.
- **video_timestamp** (<code>int | None</code>) – Optional start timestamp for document media, ignored for photo IDs.

**Returns:**

- <code>object</code> – Matching generated input-media object.

**Raises:**

- <code>ValueError</code> – If `decode_file_id` rejects the identifier.
