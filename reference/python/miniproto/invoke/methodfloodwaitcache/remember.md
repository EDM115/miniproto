# miniproto.invoke.MethodFloodWaitCache.remember()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/invoke/methodfloodwaitcache/remember/

## `miniproto.invoke.MethodFloodWaitCache.remember()`

```python
remember(request: object, error: FloodWait) -> bool
```

Record a cacheable Telegram method flood wait without shortening it.

**Parameters:**

- **request** (<code>object</code>) – Request whose innermost Telegram method identifies the wait.
- **error** (<code>[FloodWait](https://edm115.github.io/miniproto/reference/python/miniproto/errors/floodwait.md)</code>) – Classified flood-wait RPC error to reconstruct for future calls.

**Returns:**

- <code>bool</code> – `True` when the error has a cacheable generic or premium wait name;
- <code>bool</code> – otherwise `False` without modifying the cache.
