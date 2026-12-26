# miniproto.media.references.FileReferenceCache.refresh_media()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencecache/refresh-media/

## `miniproto.media.references.FileReferenceCache.refresh_media()`

```python
refresh_media(media: object, invoke: _Invoke, resolve: _Resolve) -> object
```

Renew a single unambiguous reusable send, returning the identical object on a miss.

**Parameters:**

- **media** (<code>object</code>) – Input media rejected by Telegram.
- **invoke** (<code>_Invoke</code>) – Read-only refresh request dispatcher.
- **resolve** (<code>_Resolve</code>) – Current client's peer resolver.
