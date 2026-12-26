# miniproto.observability.set_metrics_sink()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/observability/set-metrics-sink/

## `miniproto.observability.set_metrics_sink()`

```python
set_metrics_sink(sink: MetricsSink | None) -> None
```

Set the process-global metrics destination or disable metric recording.

**Parameters:**

- **sink** (<code>[MetricsSink](https://edm115.github.io/miniproto/reference/python/miniproto/observability/metricssink.md) | None</code>) – Metrics sink to use; `None` disables the global sink.
