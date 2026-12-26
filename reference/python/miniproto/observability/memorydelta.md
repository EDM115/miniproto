# miniproto.observability.MemoryDelta

Source: https://edm115.github.io/miniproto/reference/python/miniproto/observability/memorydelta/

## `miniproto.observability.MemoryDelta`

```python
MemoryDelta(start: ResourceSnapshot, end: ResourceSnapshot, peak: ResourceSnapshot) -> None
```

Start, end and peak resource snapshots for one monitored interval.

**Attributes:**

- **start** (<code>[ResourceSnapshot](https://edm115.github.io/miniproto/reference/python/miniproto/observability/resourcesnapshot.md)</code>) – First captured resource snapshot.
- **end** (<code>[ResourceSnapshot](https://edm115.github.io/miniproto/reference/python/miniproto/observability/resourcesnapshot.md)</code>) – Final captured resource snapshot.
- **peak** (<code>[ResourceSnapshot](https://edm115.github.io/miniproto/reference/python/miniproto/observability/resourcesnapshot.md)</code>) – Snapshot selected by reported RSS or tracemalloc peak bytes.

## Public members

- [`leak_suspected()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/memorydelta/leak-suspected.md) — Report whether reported RSS/peak-RSS growth exceeds the configured threshold.
