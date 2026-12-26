# miniproto.updates.manager.UpdateManager.wait_stopped()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updatemanager/wait-stopped/

## `miniproto.updates.manager.UpdateManager.wait_stopped()`

```python
wait_stopped() -> None
```

Wait for the current drainer to stop, propagating its processing failure

Call after `start` and before `stop`. Normal shutdown completes the wait. Cancelling this wait leaves the drainer running. Restarting the manager creates a new drainer and requires a new wait.

**Raises:**

- <code>RuntimeError</code> – If no drainer has been started or it has already been stopped.
- <code>Exception</code> – The current drainer's processing failure, including queue or handler errors.
