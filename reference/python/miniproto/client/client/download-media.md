# miniproto.client.Client.download_media()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/download-media/

## `miniproto.client.Client.download_media()`

```python
download_media(media: object, destination: Destination = None, **kwargs: Any) -> MediaDownloadResult
```

Download media to memory, a path or a writable destination.

Downloads default to two media lanes and bounded in-flight bytes. Multi-session mode requires a complete, known-size bot download and sibling session storage. Unsupported cases fall back to one session and emit telemetry.

**Parameters:**

- **media** (<code>object</code>) – Normalized media, raw media or compatible miniproto file ID to download.
- **destination** (<code>[Destination](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/destination.md)</code>) – `None` for an in-memory result, a path or a caller-owned writable binary stream.
- `**kwargs` (<code>Any</code>) – Range, resume, buffering, per-part retry and verification options from the media layer, plus `media_lanes` (default 2) and `multi_session` (default false). `media_lanes=0` uses the main sender.

**Returns:**

- <code>[MediaDownloadResult](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/mediadownloadresult.md)</code> – Download metadata, with `data` containing bytes when `destination` is omitted.

<details class="lifecycle" open markdown="1">
<summary>Lifecycle</summary>

Range caches own producers and read-ahead work, which may outlive this call. `range_cache=True` selects a cache tied to this login and cleared on disconnect. Explicit cache instances remain caller-owned. Await their `clear` method before disconnecting the producer.

</details>

**Raises:**

- <code>TypeError</code> – If unsupported keyword options are provided.
- <code>Exception</code> – Propagates media-location, destination and RPC failures.
