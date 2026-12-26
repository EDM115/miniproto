---
title: "miniproto.media.scheduler.MediaTransfer.acquire"
description: "Acquire a charged byte reservation, optionally overriding request priority."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.media.scheduler.MediaTransfer.acquire"
source_path: "src/miniproto/media/scheduler.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/scheduler.py#L760"
module: "miniproto.media.scheduler"
---

## `miniproto.media.scheduler.MediaTransfer.acquire()`

```python
acquire(requested_bytes: int, *, priority: MediaPriority | None = None) -> MediaPermit
```

Acquire a charged byte reservation, optionally overriding request priority.

**Parameters:**

- **requested_bytes** (<code>int</code>) – Positive payload size charged in 64 KiB units.
- **priority** (<code>[MediaPriority](/reference/python/miniproto/media/scheduler/mediapriority/) | None</code>) – Per-request foreground/background override, if needed.

**Raises:**

- <code>RuntimeError</code> – If this transfer has been closed or its shared budget is active on another event loop.
- <code>ValueError</code> – If `priority` is invalid, `requested_bytes` is non-positive or its rounded charge exceeds the per-DC or shared byte limit.
