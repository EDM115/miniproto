# miniproto.mtproto.codec.decode_message_body()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/decode-message-body/

## `miniproto.mtproto.codec.decode_message_body()`

```python
decode_message_body(data: ByteBuffer) -> ByteBuffer | object
```

Decode recognized MTProto service bodies, returning unknown input unchanged.

**Parameters:**

- **data** (<code>ByteBuffer</code>) – Exactly one MTProto body.

**Returns:**

- <code>ByteBuffer | object</code> – Service-body dataclass, ping tuple, RPC error/result or the original `ByteBuffer` input for an unknown constructor.

**Raises:**

- <code>ValueError</code> – If a recognized body is truncated, malformed or has trailing bytes.
