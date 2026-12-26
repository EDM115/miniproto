# miniproto.media.scheduler.MediaPermit

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediapermit/

## `miniproto.media.scheduler.MediaPermit`

```python
MediaPermit(scheduler: _MediaScheduler, state: _TransferState, charged_bytes: int) -> None
```

A charged scheduler reservation that must eventually be released.

Use as an async context manager or call :meth:`release`. The first release returns capacity, repeated releases do nothing. A live permit keeps its byte charge and transfer slot active after transfer closure until its owner releases it.

Bind a newly granted charge to its scheduler and transfer state.

**Parameters:**

- **scheduler** (<code>_MediaScheduler</code>) – Private owner that accounts for release capacity.
- **state** (<code>_TransferState</code>) – Registered transfer state whose live-permit count is updated.
- **charged_bytes** (<code>int</code>) – Already rounded reservation size in bytes.

## Public members

- [`release()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediapermit/release.md) — Return the allocation to the scheduler, subsequent calls do nothing.
