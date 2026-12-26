# miniproto.observability.InMemoryMetrics.record_metric()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/observability/inmemorymetrics/record-metric/

## `miniproto.observability.InMemoryMetrics.record_metric()`

```python
record_metric(name: str, value: float, *, unit: str = 'count', attributes: Mapping[str, object] | None = None) -> None
```

Append one metric event to this sink.

**Parameters:**

- **name** (<code>str</code>) – Metric name.
- **value** (<code>float</code>) – Numeric measurement.
- **unit** (<code>str</code>) – Unit label, defaulting to `"count"`.
- **attributes** (<code>Mapping[str, object] | None</code>) – Optional metric dimensions copied into the event.
