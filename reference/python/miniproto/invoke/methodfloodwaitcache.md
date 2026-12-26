# miniproto.invoke.MethodFloodWaitCache

Source: https://edm115.github.io/miniproto/reference/python/miniproto/invoke/methodfloodwaitcache/

## `miniproto.invoke.MethodFloodWaitCache`

```python
MethodFloodWaitCache(max_entries: int, *, clock: Callable[[], float] = time.monotonic) -> None
```

Bounded client-local cache for Telegram's method-scoped flood waits.

Create a bounded LRU cache using a monotonic clock.

**Parameters:**

- **max_entries** (<code>int</code>) – Maximum number of method-level waits to retain; must be positive.
- **clock** (<code>Callable[[], float]</code>) – Monotonic time source, injectable for deterministic tests.

**Raises:**

- <code>ValueError</code> – If `max_entries` is not positive.

## Public members

- [`remember()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/methodfloodwaitcache/remember.md) — Record a cacheable Telegram method flood wait without shortening it.
- [`get()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/methodfloodwaitcache/get.md) — Return a reconstructed remaining flood wait for `request`, if any.
