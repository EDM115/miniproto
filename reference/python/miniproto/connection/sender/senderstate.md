# miniproto.connection.sender.SenderState

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/senderstate/

## `miniproto.connection.sender.SenderState`

```python
SenderState(pending_count: int, connected: bool, receive_task_done: bool) -> None
```

Snapshot of sender liveness and pending RPC capacity.

**Parameters:**

- **pending_count** (<code>int</code>) – Reserved request slots, including requests awaiting send.
- **connected** (<code>bool</code>) – Whether transport and receive-loop tasks are both live.
- **receive_task_done** (<code>bool</code>) – Whether no receive loop exists or the current one has
finished.
