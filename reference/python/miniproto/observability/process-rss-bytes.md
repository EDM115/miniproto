# miniproto.observability.process_rss_bytes()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/observability/process-rss-bytes/

## `miniproto.observability.process_rss_bytes()`

```python
process_rss_bytes() -> int | None
```

Return current Windows working set or process lifetime peak Unix RSS in bytes.

**Returns:**

- <code>int | None</code> – The Windows `WorkingSetSize` or Unix `ru_maxrss` counter, including macOS, normalized to bytes. Return `None` when the platform cannot provide it.
