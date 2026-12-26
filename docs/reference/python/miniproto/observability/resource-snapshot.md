---
title: "miniproto.observability.resource_snapshot"
description: "Capture the reported RSS counter, active tracemalloc counters and GC object count."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.observability.resource_snapshot"
source_path: "src/miniproto/observability.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/observability.py#L336"
aliases: ["miniproto.resource_snapshot"]
module: "miniproto.observability"
---

## `miniproto.observability.resource_snapshot()`

```python
resource_snapshot() -> ResourceSnapshot
```

Capture the reported RSS counter, active tracemalloc counters and GC object count.

**Returns:**

- <code>[ResourceSnapshot](/reference/python/miniproto/observability/resourcesnapshot/)</code> – A resource snapshot with current Windows working set or process lifetime peak Unix RSS. RSS may be unavailable on some platforms.
