# miniproto.observability.ResourceSnapshot

Source: https://edm115.github.io/miniproto/reference/python/miniproto/observability/resourcesnapshot/

## `miniproto.observability.ResourceSnapshot`

```python
ResourceSnapshot(timestamp: float, rss_bytes: int | None, traced_current_bytes: int | None, traced_peak_bytes: int | None, gc_objects: int) -> None
```

Point-in-time process and tracemalloc memory counters.

**Attributes:**

- **timestamp** (<code>float</code>) – Wall-clock capture time in seconds since the epoch.
- **rss_bytes** (<code>int | None</code>) – Current working set on Windows, process lifetime peak RSS from `getrusage` on Unix, including macOS, or `None` if unavailable.
- **traced_current_bytes** (<code>int | None</code>) – Current tracemalloc allocation bytes, if tracing.
- **traced_peak_bytes** (<code>int | None</code>) – Peak tracemalloc allocation bytes, if tracing.
- **gc_objects** (<code>int</code>) – Number of objects tracked by the garbage collector.
