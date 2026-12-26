# miniproto.mtproto.state.MTProtoState.queue_ack()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/queue-ack/

## `miniproto.mtproto.state.MTProtoState.queue_ack()`

```python
queue_ack(msg_id: int) -> None
```

Queue one message ID for a future `msgs_ack` body.

**Parameters:**

- **msg_id** (<code>int</code>) – Server message ID to acknowledge.
