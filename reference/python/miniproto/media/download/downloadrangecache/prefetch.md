# miniproto.media.download.DownloadRangeCache.prefetch()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/download/downloadrangecache/prefetch/

## `miniproto.media.download.DownloadRangeCache.prefetch()`

```python
prefetch(key: str, offset: int, limit: int, fetch: Callable[[], Awaitable[bytes]]) -> None
```

Schedule a best-effort cached fetch, skipping it when 32 background tasks are active.

**Parameters:**

- **key** (<code>str</code>) – Stable media identity partitioning cache entries.
- **offset** (<code>int</code>) – Starting byte of the speculative range.
- **limit** (<code>int</code>) – Requested speculative range length.
- **fetch** (<code>Callable[[], Awaitable[bytes]]</code>) – Async producer used if this range is not cached or pending.
