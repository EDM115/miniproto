# miniproto.mtproto.codec.BadMsgNotification

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/badmsgnotification/

## `miniproto.mtproto.codec.BadMsgNotification`

```python
BadMsgNotification(bad_msg_id: int, bad_msg_seq_no: int, error_code: int) -> None
```

MTProto notice that a message ID, sequence number or other field was invalid.

**Attributes:**

- **bad_msg_id** (<code>int</code>) – Rejected message ID.
- **bad_msg_seq_no** (<code>int</code>) – Rejected sequence number.
- **error_code** (<code>int</code>) – MTProto validation error code.
