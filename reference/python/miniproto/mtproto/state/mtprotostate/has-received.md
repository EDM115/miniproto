# miniproto.mtproto.state.MTProtoState.has_received()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/has-received/

## `miniproto.mtproto.state.MTProtoState.has_received()`

```python
has_received(msg_id: int) -> bool
```

Return whether this session still has a receipt for the given server message.

**Parameters:**

- **msg_id** (<code>int</code>) – Server-generated message identifier.
