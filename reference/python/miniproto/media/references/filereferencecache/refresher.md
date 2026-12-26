# miniproto.media.references.FileReferenceCache.refresher()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencecache/refresher/

## `miniproto.media.references.FileReferenceCache.refresher()`

```python
refresher(media: object, invoke: _Invoke, resolve: _Resolve) -> AsyncFileReferenceRefresher | None
```

Bind the download's retained source and login to a one-shot renewal callback.

**Parameters:**

- **media** (<code>object</code>) – Original raw or normalized media, detached location or local file ID.
- **invoke** (<code>_Invoke</code>) – Current client's ordinary read RPC path.
- **resolve** (<code>_Resolve</code>) – Current client's peer resolver.
