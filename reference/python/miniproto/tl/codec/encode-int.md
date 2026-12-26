# miniproto.tl.codec.encode_int()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/encode-int/

## `miniproto.tl.codec.encode_int()`

```python
encode_int(value: int) -> bytes
```

Encode a signed TL `int`.

**Parameters:**

- **value** (<code>int</code>) – Integer to encode.

**Returns:**

- <code>bytes</code> – Four little-endian TL bytes.
