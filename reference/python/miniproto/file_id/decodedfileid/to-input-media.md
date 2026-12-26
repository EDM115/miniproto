# miniproto.file_id.DecodedFileId.to_input_media()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/file_id/decodedfileid/to-input-media/

## `miniproto.file_id.DecodedFileId.to_input_media()`

```python
to_input_media(*, spoiler: bool = False, ttl_seconds: int | None = None, video_cover: object | None = None, video_timestamp: int | None = None) -> object
```

Build the matching Telegram input-media object.

**Parameters:**

- **spoiler** (<code>bool</code>) – Request Telegram's spoiler presentation for the media.
- **ttl_seconds** (<code>int | None</code>) – Optional self-destruct timer forwarded to Telegram.
- **video_cover** (<code>object | None</code>) – Optional document video-cover input object, ignored for photo IDs.
- **video_timestamp** (<code>int | None</code>) – Optional document video start timestamp, ignored for photo IDs.

**Returns:**

- <code>object</code> – `InputMediaPhoto` for photo IDs or `InputMediaDocument` for document IDs.
