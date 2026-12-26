# miniproto.mtproto.codec.encode_unencrypted_message()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/encode-unencrypted-message/

## `miniproto.mtproto.codec.encode_unencrypted_message()`

```python
encode_unencrypted_message(msg_id: int, body: bytes | object) -> bytes
```

Frame an unencrypted MTProto message with `auth_key_id = 0`.

**Parameters:**

- **msg_id** (<code>int</code>) – MTProto message identifier.
- **body** (<code>bytes | object</code>) – Raw body bytes or a supported encodable body object.

**Returns:**

- <code>bytes</code> – Complete unencrypted MTProto envelope bytes.
