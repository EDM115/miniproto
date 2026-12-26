# miniproto.client.Client.connect()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/connect/

## `miniproto.client.Client.connect()`

```python
connect() -> None
```

Mark the client connected and start update handling when enabled.

Repeated calls retain the running update manager. The method serializes with `disconnect` and rolls back local connection state if startup fails. Signed-in sessions bootstrap a missing cursor or fetch updates received offline.

**Raises:**

- <code>Exception</code> – Propagates storage, sender or update-manager startup failures.
