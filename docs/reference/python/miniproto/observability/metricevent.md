---
title: "miniproto.observability.MetricEvent"
description: "Immutable metric event recorded with a unit, attributes and wall-clock timestamp."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.observability.MetricEvent"
source_path: "src/miniproto/observability.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/observability.py#L45"
aliases: ["miniproto.MetricEvent"]
module: "miniproto.observability"
---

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
