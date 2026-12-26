# miniproto.tl.codec.encode_constructor_id()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/encode-constructor-id/

## `miniproto.tl.codec.encode_constructor_id()`

```python
encode_constructor_id(value: int) -> bytes
```

Encode a TL constructor identifier as an unsigned 32-bit value.

**Parameters:**

- **value** (<code>int</code>) – Constructor ID; only its low 32 bits are encoded.

**Returns:**

- <code>bytes</code> – Four little-endian constructor bytes.
