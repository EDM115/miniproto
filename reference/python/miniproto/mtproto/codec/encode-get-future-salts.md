# miniproto.mtproto.codec.encode_get_future_salts()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/encode-get-future-salts/

## `miniproto.mtproto.codec.encode_get_future_salts()`

```python
encode_get_future_salts(num: int) -> bytes
```

Encode an MTProto `get_future_salts` request.

**Parameters:**

- **num** (<code>int</code>) – Maximum number of future salts, from 1 through 64.

**Raises:**

- <code>ValueError</code> – If the requested count lies outside the protocol range.
