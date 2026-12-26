# miniproto.tl.codec.encode_int256()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/encode-int256/

## `miniproto.tl.codec.encode_int256()`

```python
encode_int256(value: int) -> bytes
```

Encode an unsigned 256-bit TL integer.

**Parameters:**

- **value** (<code>int</code>) – Integer in the inclusive range `0` through `2**256 - 1`.

**Returns:**

- <code>bytes</code> – Thirty-two little-endian bytes.
