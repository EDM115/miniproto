# miniproto.media.scheduler.MediaTransfer.acquire()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediatransfer/acquire/

## `miniproto.media.scheduler.MediaTransfer.acquire()`

```python
acquire(requested_bytes: int, *, priority: MediaPriority | None = None) -> MediaPermit
```

Acquire a charged byte reservation, optionally overriding request priority.

**Parameters:**

- **requested_bytes** (<code>int</code>) – Positive payload size charged in 64 KiB units.
- **priority** (<code>[MediaPriority](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediapriority.md) | None</code>) – Per-request foreground/background override, if needed.

**Raises:**

- <code>RuntimeError</code> – If this transfer has been closed or its shared budget is active on another event loop.
- <code>ValueError</code> – If `priority` is invalid, `requested_bytes` is non-positive or its rounded charge exceeds the per-DC or shared byte limit.
