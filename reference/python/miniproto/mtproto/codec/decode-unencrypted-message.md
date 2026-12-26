# miniproto.mtproto.codec.decode_unencrypted_message()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/decode-unencrypted-message/

## `miniproto.mtproto.codec.decode_unencrypted_message()`

```python
decode_unencrypted_message(packet: ByteBuffer) -> UnencryptedMessage
```

Validate and decode an unencrypted MTProto envelope.

**Parameters:**

- **packet** (<code>ByteBuffer</code>) – Complete unencrypted packet bytes.

**Returns:**

- <code>[UnencryptedMessage](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/unencryptedmessage.md)</code> – Message identifier and a body memoryview.

**Raises:**

- <code>ValueError</code> – If the packet is too short, nonzero-authenticated or malformed.
