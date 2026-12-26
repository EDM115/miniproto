# miniproto.updates.manager.UpdateManager.stop()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updatemanager/stop/

## `miniproto.updates.manager.UpdateManager.stop()`

```python
stop() -> None
```

Cancel and await the raw-update drainer without closing either queue.

Cancellation while a raw item is being processed can interrupt that processing. If an already-completed drainer failed, this method re-raises its exception.

**Raises:**

- <code>Exception</code> – The completed drainer's exception, if any.
