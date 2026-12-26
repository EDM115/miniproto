# miniproto.observability.MemoryMonitor

Source: https://edm115.github.io/miniproto/reference/python/miniproto/observability/memorymonitor/

## `miniproto.observability.MemoryMonitor`

```python
MemoryMonitor(*, trace_allocations: bool = False) -> None
```

Collect resource snapshots and optionally manage a temporary tracemalloc session.

**Attributes:**

- **trace_allocations** – Whether :meth:`start` may enable tracemalloc.

Initialize a monitor.

**Parameters:**

- **trace_allocations** (<code>bool</code>) – Start tracemalloc on :meth:`start` only when it is not already active.

## Public members

- [`start()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/memorymonitor/start.md) — Start a monitoring interval and return its initial resource snapshot.
- [`sample()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/memorymonitor/sample.md) — Capture and retain an additional snapshot.
- [`finish()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/memorymonitor/finish.md) — Capture the final snapshot and summarize the monitored interval.
