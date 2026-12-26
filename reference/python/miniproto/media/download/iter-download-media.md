# miniproto.media.download.iter_download_media()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/download/iter-download-media/

## `miniproto.media.download.iter_download_media()`

```python
iter_download_media(invoke: RawInvoker, media: object, **kwargs: Any) -> AsyncGenerator[bytes]
```

Resolve a supported media object and stream it through :func:`iter_download`.

**Parameters:**

- **invoke** (<code>RawInvoker</code>) – Async raw-RPC invoker used for file requests.
- **media** (<code>object</code>) – A :class:`Media`, file ID, raw document, photo, message, story, web document or input file location. Protected sources bypass shared range caches.
- **kwargs** (<code>Any</code>) – Download options forwarded to :func:`iter_download`, missing cache keys and total sizes are inferred when possible.

**Yields:**

- <code>AsyncGenerator[bytes]</code> – Ordered byte chunks with the caching, CDN and integrity checks of :func:`iter_download`. Closing this wrapper closes its nested iterator and joins transfer-owned tasks, borrowed cache work remains cache-owned.

**Raises:**

- <code>[MediaDownloadError](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/mediadownloaderror.md)</code> – `media` cannot be resolved to an input file location.
- <code>CancelledError</code> – The active stream is cancelled, transfer-owned part tasks are cancelled and joined.
