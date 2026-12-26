# miniproto.mtproto.codec.DecodedEncryptedMessage

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/decodedencryptedmessage/

## `miniproto.mtproto.codec.DecodedEncryptedMessage`

```python
DecodedEncryptedMessage(auth_key_id: bytes, server_salt: int, session_id: int, msg_id: int, seq_no: int, body: ByteBuffer, padding: ByteBuffer) -> None
```

Authenticated encrypted MTProto envelope with decrypted body and padding.

**Attributes:**

- **auth_key_id** (<code>bytes</code>) – Eight-byte authorization-key identifier from the envelope.
- **server_salt** (<code>int</code>) – Decrypted 64-bit server salt.
- **session_id** (<code>int</code>) – Decrypted 64-bit session ID.
- **msg_id** (<code>int</code>) – MTProto message ID.
- **seq_no** (<code>int</code>) – MTProto sequence number.
- **body** (<code>ByteBuffer</code>) – Decrypted message body view.
- **padding** (<code>ByteBuffer</code>) – Decrypted trailing padding view.
