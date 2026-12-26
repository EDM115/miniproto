# miniproto.auth.key_exchange.ResPQ.deserialize()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/respq/deserialize/

## `miniproto.auth.key_exchange.ResPQ.deserialize()`

```python
deserialize(data: bytes | memoryview) -> Self
```

Decode a complete `resPQ` payload.

**Parameters:**

- **data** (<code>bytes | memoryview</code>) – Constructor-prefixed TL bytes returned by Telegram for `req_pq_multi`.

**Raises:**

- <code>[TLCodecError](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/tlcodecerror.md)</code> – If the constructor ID is not `resPQ` or trailing bytes remain.
