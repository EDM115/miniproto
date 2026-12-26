# miniproto.observability.InMemoryMetrics

Source: https://edm115.github.io/miniproto/reference/python/miniproto/observability/inmemorymetrics/

## `miniproto.observability.InMemoryMetrics`

```python
InMemoryMetrics(events: list[MetricEvent] = list()) -> None
```

Simple in-memory `MetricsSink` useful for tests and local diagnostics.

**Attributes:**

- **events** (<code>list[[MetricEvent](https://edm115.github.io/miniproto/reference/python/miniproto/observability/metricevent.md)]</code>) – Recorded metric events in insertion order.

## Public members

- [`record_metric()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/inmemorymetrics/record-metric.md) — Append one metric event to this sink.
