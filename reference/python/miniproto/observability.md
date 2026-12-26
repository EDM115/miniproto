# miniproto.observability

Source: https://edm115.github.io/miniproto/reference/python/miniproto/observability/

## `miniproto.observability`

Structured logging, lightweight metrics and process-memory observation helpers.

## Types and constants

- [`LogFormat`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/logformat.md) — Public attribute `miniproto.observability.LogFormat`.

## Classes

- [`MetricsSink`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/metricssink.md) — Protocol implemented by destinations that accept metric events.
- [`MetricEvent`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/metricevent.md) — Immutable metric event recorded with a unit, attributes and wall-clock timestamp.
- [`InMemoryMetrics`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/inmemorymetrics.md) — Simple in-memory `MetricsSink` useful for tests and local diagnostics.
- [`ResourceSnapshot`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/resourcesnapshot.md) — Point-in-time process and tracemalloc memory counters.
- [`MemoryDelta`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/memorydelta.md) — Start, end and peak resource snapshots for one monitored interval.
- [`MemoryMonitor`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/memorymonitor.md) — Collect resource snapshots and optionally manage a temporary tracemalloc session.
- [`StructuredFormatter`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/structuredformatter.md) — Formatter that redacts structured events and optionally emits compact JSON.

## Functions

- [`get_logger()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/get-logger.md) — Return the root miniproto logger or a named child logger.
- [`configure_logging()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/configure-logging.md) — Install one redacting handler on the miniproto root logger.
- [`emit_event()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/emit-event.md) — Emit one structured miniproto event if the level is enabled.
- [`set_metrics_sink()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/set-metrics-sink.md) — Set the process-global metrics destination or disable metric recording.
- [`get_metrics_sink()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/get-metrics-sink.md) — Return the currently configured process-global metrics sink, if any.
- [`record_metric()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/record-metric.md) — Redact attributes and record a metric synchronously, suppressing sink failures.
- [`resource_snapshot()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/resource-snapshot.md) — Capture the reported RSS counter, active tracemalloc counters and GC object count.
- [`process_rss_bytes()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/process-rss-bytes.md) — Return current Windows working set or process lifetime peak Unix RSS in bytes.
- [`current_process_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/current-process-id.md) — Return the current operating-system process identifier.
- [`to_jsonable()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/to-jsonable.md) — Recursively convert supported observability values into JSON-compatible shapes.
