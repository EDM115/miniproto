# miniproto.media.download.media_from_raw()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/download/media-from-raw/

## `miniproto.media.download.media_from_raw()`

```python
media_from_raw(raw: object) -> Media | None
```

Normalize supported raw Telegram media shapes into a :class:`Media` record.

**Parameters:**

- **raw** (<code>object</code>) – `Media`, `Message`, `UpdateShortSentMessage`, `StoryItem`, document/photo media, document, photo, web document or input location.

**Returns:**

- <code>[Media](https://edm115.github.io/miniproto/reference/python/miniproto/types/media.md) | None</code> – A normalized media record or `None` when `raw` is unsupported or absent.
