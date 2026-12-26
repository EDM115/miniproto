# miniproto.updates.manager.UpdateManager.feed_raw_update()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updatemanager/feed-raw-update/

## `miniproto.updates.manager.UpdateManager.feed_raw_update()`

```python
feed_raw_update(raw_update: object) -> None
```

Offer a raw Telegram update to the bounded background-processing queue.

Queue-full behavior is controlled by `ClientConfig.update_queue_overflow`: `"raise"` propagates `asyncio.QueueFull`, `"drop_newest"` discards this update `"drop_oldest"` replaces the oldest queued update and `"wait"` waits for capacity.

**Parameters:**

- **raw_update** (<code>object</code>) – Decoded Telegram update or update-container object to enqueue.

**Raises:**

- <code>Exception</code> – An already-failed drainer's exception, before accepting another raw update.
