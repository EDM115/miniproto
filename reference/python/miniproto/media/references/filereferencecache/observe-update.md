# miniproto.media.references.FileReferenceCache.observe_update()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencecache/observe-update/

## `miniproto.media.references.FileReferenceCache.observe_update()`

```python
observe_update(update: Any) -> None
```

Index one raw update after the update manager has ordered and committed it.

**Parameters:**

- **update** (<code>Any</code>) – Individual Update or reconstructed raw Message, never an Updates envelope.
