# miniproto.mtproto.codec.UnencryptedMessage

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/unencryptedmessage/

## `miniproto.mtproto.codec.UnencryptedMessage`

```python
UnencryptedMessage(msg_id: int, body: ByteBuffer) -> None
```

Unencrypted MTProto envelope carrying a message ID and raw body.

**Attributes:**

- **msg_id** (<code>int</code>) – MTProto message ID.
- **body** (<code>ByteBuffer</code>) – Raw unencrypted message-body view.
