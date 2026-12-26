# miniproto.observability.MetricEvent

Source: https://edm115.github.io/miniproto/reference/python/miniproto/observability/metricevent/

## `miniproto.observability.MetricEvent`

```python
MetricEvent(name: str, value: float, unit: str = 'count', attributes: Mapping[str, object] = dict(), timestamp: float = time.time()) -> None
```

Immutable metric event recorded with a unit, attributes and wall-clock timestamp.

**Attributes:**

- **name** (<code>str</code>) – Metric name.
- **value** (<code>float</code>) – Numeric measurement.
- **unit** (<code>str</code>) – Unit label, defaulting to `"count"`.
- **attributes** (<code>Mapping[str, object]</code>) – Metric dimensions, shallow-copied by `InMemoryMetrics.record_metric`. Constructing `MetricEvent` directly retains the supplied mapping.
- **timestamp** (<code>float</code>) – Wall-clock record time in seconds since the epoch.
