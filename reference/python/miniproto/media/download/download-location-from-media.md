# miniproto.media.download.download_location_from_media()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/download/download-location-from-media/

## `miniproto.media.download.download_location_from_media()`

```python
download_location_from_media(media: object) -> object
```

Resolve a media model, raw Telegram object, file ID or input location for download.

**Parameters:**

- **media** (<code>object</code>) – Supported high-level, raw, encoded or already-resolved media input.

**Returns:**

- <code>object</code> – An `InputFileLocation` for `upload.getFile` or an `InputWebFileLocation` for `upload.getWebFile`. Remote URLs are never fetched directly.

**Raises:**

- <code>[MediaDownloadError](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/mediadownloaderror.md)</code> – The object has no download-capable document or photo location.
