# miniproto.observability.record_metric()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/observability/record-metric/

## `miniproto.observability.record_metric()`

```python
record_metric(name: str, value: float, *, unit: str = 'count', attributes: Mapping[str, object] | None = None) -> None
```

Redact attributes and record a metric synchronously, suppressing sink failures.

**Parameters:**

- **name** (<code>str</code>) – Metric name.
- **value** (<code>float</code>) – Numeric measurement.
- **unit** (<code>str</code>) – Unit label, defaulting to `"count"`.
- **attributes** (<code>Mapping[str, object] | None</code>) – Optional metric dimensions sanitized with the logging redaction helpers.
