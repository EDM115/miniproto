# miniproto.mtproto.codec.BadServerSalt

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/badserversalt/

## `miniproto.mtproto.codec.BadServerSalt`

```python
BadServerSalt(bad_msg_id: int, bad_msg_seq_no: int, error_code: int, new_server_salt: int) -> None
```

MTProto bad-message notice that additionally carries a replacement server salt.

**Attributes:**

- **bad_msg_id** (<code>int</code>) – Rejected message ID.
- **bad_msg_seq_no** (<code>int</code>) – Rejected sequence number.
- **error_code** (<code>int</code>) – MTProto validation error code.
- **new_server_salt** (<code>int</code>) – Replacement 64-bit server salt.
