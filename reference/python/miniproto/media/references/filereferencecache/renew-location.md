# miniproto.media.references.FileReferenceCache.renew_location()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencecache/renew-location/

## `miniproto.media.references.FileReferenceCache.renew_location()`

```python
renew_location(location: _Location, invoke: _Invoke, resolve: _Resolve) -> _Location
```

Renew one rejected input without recursively retrying the lookup that owns its lock.

**Parameters:**

- **location** (<code>_Location</code>) – Original download location or outgoing document or photo.
- **invoke** (<code>_Invoke</code>) – Current client's read-only lookup path.
- **resolve** (<code>_Resolve</code>) – Current client's peer resolver.
