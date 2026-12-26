# miniproto.media.scheduler.MediaTransfer

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediatransfer/

## `miniproto.media.scheduler.MediaTransfer`

```python
MediaTransfer(registry: MediaSchedulerRegistry, *, transfer_id: str, dc_id: int, direction: MediaDirection, total_size: int | None, priority: MediaPriority) -> None
```

A caller-owned transfer registration that can acquire fair media permits.

Register this transfer using its direction, priority and size class.

**Parameters:**

- **registry** (<code>[MediaSchedulerRegistry](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediaschedulerregistry.md)</code>) – Registry that owns the selected scheduler.
- **transfer_id** (<code>str</code>) – Unique registry-generated transfer name.
- **dc_id** (<code>int</code>) – Initial data-centre binding.
- **direction** (<code>[MediaDirection](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediadirection.md)</code>) – Upload or download scheduler direction.
- **total_size** (<code>int | None</code>) – Known total bytes. Sizes of at least 20 MiB and `None` classify as large.
- **priority** (<code>[MediaPriority](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediapriority.md)</code>) – Default foreground or background request priority.

## Public members

- [`acquire()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediatransfer/acquire.md) — Acquire a charged byte reservation, optionally overriding request priority.
- [`rebind()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediatransfer/rebind.md) — Move queued and future requests to `dc_id` while live permits drain in place.
- [`close()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediatransfer/close.md) — Cancel queued acquires and reject new ones, leaving live permits charged until release.
