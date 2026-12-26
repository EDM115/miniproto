# miniproto.mtproto.state.MTProtoState.record_incoming()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/record-incoming/

## `miniproto.mtproto.state.MTProtoState.record_incoming()`

```python
record_incoming(msg_id: int, *, content_related: bool = True) -> bool
```

Record a server message unless it is already known, without envelope validation.

**Parameters:**

- **msg_id** (<code>int</code>) – Server message ID.
- **content_related** (<code>bool</code>) – Queue an acknowledgement when `True` (the default).

**Returns:**

- <code>bool</code> – `True` for a newly recorded ID, otherwise `False`.
