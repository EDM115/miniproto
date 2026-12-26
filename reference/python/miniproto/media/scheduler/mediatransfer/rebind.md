# miniproto.media.scheduler.MediaTransfer.rebind()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediatransfer/rebind/

## `miniproto.media.scheduler.MediaTransfer.rebind()`

```python
rebind(dc_id: int) -> None
```

Move queued and future requests to `dc_id` while live permits drain in place.

**Parameters:**

- **dc_id** (<code>int</code>) – Destination data-centre identifier.

**Raises:**

- <code>RuntimeError</code> – If this transfer has been closed.
