# miniproto.mtproto.codec.encode_message_body()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/encode-message-body/

## `miniproto.mtproto.codec.encode_message_body()`

```python
encode_message_body(body: ByteBuffer | object) -> bytes
```

Encode raw, generated or built-in MTProto service message bodies.

**Parameters:**

- **body** (<code>ByteBuffer | object</code>) – Bytes, generated TL object or supported service-body object.

**Returns:**

- <code>bytes</code> – Constructor-prefixed MTProto body bytes where applicable.

**Raises:**

- <code>TypeError</code> – If the body is not supported by this codec.
