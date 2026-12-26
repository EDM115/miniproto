---
title: "miniproto.observability.MemoryDelta"
description: "Start, end and peak resource snapshots for one monitored interval."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.observability.MemoryDelta"
source_path: "src/miniproto/observability.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/observability.py#L107"
aliases: ["miniproto.MemoryDelta"]
module: "miniproto.observability"
---

## `miniproto.observability.MemoryDelta`

```python
MemoryDelta(start: ResourceSnapshot, end: ResourceSnapshot, peak: ResourceSnapshot) -> None
```

Start, end and peak resource snapshots for one monitored interval.

**Attributes:**

- **start** (<code>[ResourceSnapshot](/reference/python/miniproto/observability/resourcesnapshot/)</code>) – First captured resource snapshot.
- **end** (<code>[ResourceSnapshot](/reference/python/miniproto/observability/resourcesnapshot/)</code>) – Final captured resource snapshot.
- **peak** (<code>[ResourceSnapshot](/reference/python/miniproto/observability/resourcesnapshot/)</code>) – Snapshot selected by reported RSS or tracemalloc peak bytes.

## Public members

- [`leak_suspected()`](/reference/python/miniproto/observability/memorydelta/leak-suspected/) — Report whether reported RSS/peak-RSS growth exceeds the configured threshold.
