# miniproto.observability.resource_snapshot()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/observability/resource-snapshot/

## `miniproto.observability.resource_snapshot()`

```python
resource_snapshot() -> ResourceSnapshot
```

Capture the reported RSS counter, active tracemalloc counters and GC object count.

**Returns:**

- <code>[ResourceSnapshot](https://edm115.github.io/miniproto/reference/python/miniproto/observability/resourcesnapshot.md)</code> – A resource snapshot with current Windows working set or process lifetime peak Unix RSS. RSS may be unavailable on some platforms.
