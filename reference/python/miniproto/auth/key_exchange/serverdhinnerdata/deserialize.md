# miniproto.auth.key_exchange.ServerDHInnerData.deserialize()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/serverdhinnerdata/deserialize/

## `miniproto.auth.key_exchange.ServerDHInnerData.deserialize()`

```python
deserialize(data: bytes | memoryview) -> Self
```

Decode a complete `server_DH_inner_data` payload.

**Parameters:**

- **data** (<code>bytes | memoryview</code>) – Constructor-prefixed TL bytes for the inner DH payload.

**Raises:**

- <code>[TLCodecError](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/tlcodecerror.md)</code> – If the constructor is unexpected or bytes remain after decoding.
