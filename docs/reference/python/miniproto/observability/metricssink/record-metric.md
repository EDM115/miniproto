---
title: "miniproto.observability.MetricsSink.record_metric"
description: "Accept one metric measurement from miniproto."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.observability.MetricsSink.record_metric"
source_path: "src/miniproto/observability.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/observability.py#L32"
aliases: ["miniproto.MetricsSink.record_metric"]
module: "miniproto.observability"
---

## `miniproto.observability.MetricsSink.record_metric()`

```python
record_metric(name: str, value: float, *, unit: str = 'count', attributes: Mapping[str, object] | None = None) -> None
```

Accept one metric measurement from miniproto.

**Parameters:**

- **name** (<code>str</code>) – Metric name.
- **value** (<code>float</code>) – Numeric measurement.
- **unit** (<code>str</code>) – Unit label, defaulting to `"count"`.
- **attributes** (<code>Mapping[str, object] | None</code>) – Optional metric dimensions.
