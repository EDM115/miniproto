# miniproto.client.Client.wait_for_updates()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/wait-for-updates/

## `miniproto.client.Client.wait_for_updates()`

```python
wait_for_updates() -> None
```

Wait for the current update-processing task to stop or fail

Call after `connect` with updates enabled and before `disconnect`. A normal disconnect completes the wait. Queue, handler, storage and recovery failures propagate as soon as the task fails. Cancelling this wait leaves update processing running. A later `connect` can start a new task after the failure's cause is resolved and requires a new wait, persisted events are not automatically replayed.

**Raises:**

- <code>RuntimeError</code> – If no update task has been started or it has already been stopped.
- <code>Exception</code> – The current update task's processing failure.
