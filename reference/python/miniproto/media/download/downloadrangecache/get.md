# miniproto.media.download.DownloadRangeCache.get()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/download/downloadrangecache/get/

## `miniproto.media.download.DownloadRangeCache.get()`

```python
get(key: str, offset: int, limit: int) -> bytes | None
```

Return and refresh an exact cached range or `None` on a cache miss.

**Parameters:**

- **key** (<code>str</code>) – Stable media identity partitioning cache entries.
- **offset** (<code>int</code>) – Exact starting byte offset of the desired range.
- **limit** (<code>int</code>) – Exact requested byte length.
