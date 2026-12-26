# miniproto.media.download.DownloadRangeCache.put()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/download/downloadrangecache/put/

## `miniproto.media.download.DownloadRangeCache.put()`

```python
put(key: str, offset: int, limit: int, payload: bytes) -> None
```

Store a non-empty fitting range and evict least-recently-used entries.

**Parameters:**

- **key** (<code>str</code>) – Stable media identity partitioning cache entries.
- **offset** (<code>int</code>) – Exact starting byte offset represented by `payload`.
- **limit** (<code>int</code>) – Wire request length associated with the cache key.
- **payload** (<code>bytes</code>) – Non-empty response bytes, oversized payloads are skipped and buffers are not zeroized.
