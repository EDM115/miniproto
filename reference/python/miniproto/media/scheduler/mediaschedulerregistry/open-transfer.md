# miniproto.media.scheduler.MediaSchedulerRegistry.open_transfer()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediaschedulerregistry/open-transfer/

## `miniproto.media.scheduler.MediaSchedulerRegistry.open_transfer()`

```python
open_transfer(*, dc_id: int, direction: MediaDirection, total_size: int | None, priority: MediaPriority = 'foreground') -> MediaTransfer
```

Open a transfer with foreground priority by default.

**Parameters:**

- **dc_id** (<code>int</code>) – Positive Telegram data-centre identifier.
- **direction** (<code>[MediaDirection](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediadirection.md)</code>) – Whether requests upload or download.
- **total_size** (<code>int | None</code>) – Known size or `None` to conservatively classify it as large.
- **priority** (<code>[MediaPriority](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediapriority.md)</code>) – `foreground` by default, eligible background requests get preference after eight foreground grants.

**Raises:**

- <code>ValueError</code> – If the DC, direction, size or priority is invalid.
