---
title: "miniproto.media.scheduler.MediaTransfer"
description: "A caller-owned transfer registration that can acquire fair media permits."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.media.scheduler.MediaTransfer"
source_path: "src/miniproto/media/scheduler.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/scheduler.py#L716"
module: "miniproto.media.scheduler"
---

## `miniproto.media.scheduler.MediaTransfer`

```python
MediaTransfer(registry: MediaSchedulerRegistry, *, transfer_id: str, dc_id: int, direction: MediaDirection, total_size: int | None, priority: MediaPriority) -> None
```

A caller-owned transfer registration that can acquire fair media permits.

Register this transfer using its direction, priority and size class.

**Parameters:**

- **registry** (<code>[MediaSchedulerRegistry](/reference/python/miniproto/media/scheduler/mediaschedulerregistry/)</code>) – Registry that owns the selected scheduler.
- **transfer_id** (<code>str</code>) – Unique registry-generated transfer name.
- **dc_id** (<code>int</code>) – Initial data-centre binding.
- **direction** (<code>[MediaDirection](/reference/python/miniproto/media/scheduler/mediadirection/)</code>) – Upload or download scheduler direction.
- **total_size** (<code>int | None</code>) – Known total bytes. Sizes of at least 20 MiB and `None` classify as large.
- **priority** (<code>[MediaPriority](/reference/python/miniproto/media/scheduler/mediapriority/)</code>) – Default foreground or background request priority.

## Public members

- [`acquire()`](/reference/python/miniproto/media/scheduler/mediatransfer/acquire/) — Acquire a charged byte reservation, optionally overriding request priority.
- [`rebind()`](/reference/python/miniproto/media/scheduler/mediatransfer/rebind/) — Move queued and future requests to `dc_id` while live permits drain in place.
- [`close()`](/reference/python/miniproto/media/scheduler/mediatransfer/close/) — Cancel queued acquires and reject new ones, leaving live permits charged until release.
