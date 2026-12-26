# miniproto.invoke.MethodFloodWaitCache.get()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/invoke/methodfloodwaitcache/get/

## `miniproto.invoke.MethodFloodWaitCache.get()`

```python
get(request: object) -> FloodWait | None
```

Return a reconstructed remaining flood wait for `request`, if any.

The selected entry is removed lazily when this lookup observes its
expiration. A returned wait uses the current request as context while
preserving the original error type and metadata.

**Parameters:**

- **request** (<code>object</code>) – Request whose innermost method selects a cached flood wait.
