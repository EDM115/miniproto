# miniproto.observability.MemoryDelta.leak_suspected()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/observability/memorydelta/leak-suspected/

## `miniproto.observability.MemoryDelta.leak_suspected()`

```python
leak_suspected(*, rss_threshold_bytes: int = 64 * 1024 * 1024) -> bool
```

Report whether reported RSS/peak-RSS growth exceeds the configured threshold.

**Parameters:**

- **rss_threshold_bytes** (<code>int</code>) – Strict reported-RSS growth threshold; defaults to 64 MiB.

**Returns:**

- <code>bool</code> – `True` only when both RSS snapshots exist and reported growth exceeds the threshold.
- <code>bool</code> – On Unix this evaluates lifetime-peak RSS growth, not a leak diagnosis from current RSS.
