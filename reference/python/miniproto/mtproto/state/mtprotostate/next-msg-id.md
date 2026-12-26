# miniproto.mtproto.state.MTProtoState.next_msg_id()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/next-msg-id/

## `miniproto.mtproto.state.MTProtoState.next_msg_id()`

```python
next_msg_id() -> int
```

Allocate a strictly increasing client MTProto message ID.

**Returns:**

- <code>int</code> – Timestamp-derived message ID divisible by four, at least four greater than the previous ID.
