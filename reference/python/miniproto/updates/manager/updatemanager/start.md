# miniproto.updates.manager.UpdateManager.start()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updatemanager/start/

## `miniproto.updates.manager.UpdateManager.start()`

```python
start() -> None
```

Restore persistent state and start draining queued raw updates.

Repeated calls retain the existing drainer when it is still running. A failed load propagates and no new drainer is started.
