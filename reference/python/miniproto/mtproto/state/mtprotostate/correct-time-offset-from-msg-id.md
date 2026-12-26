# miniproto.mtproto.state.MTProtoState.correct_time_offset_from_msg_id()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/correct-time-offset-from-msg-id/

## `miniproto.mtproto.state.MTProtoState.correct_time_offset_from_msg_id()`

```python
correct_time_offset_from_msg_id(msg_id: int) -> None
```

Refresh the server-time offset and restart client message-ID monotonicity.

**Parameters:**

- **msg_id** (<code>int</code>) – Server message ID supplying the authoritative timestamp.
