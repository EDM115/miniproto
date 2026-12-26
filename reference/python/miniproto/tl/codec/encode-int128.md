# miniproto.tl.codec.encode_int128()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/encode-int128/

## `miniproto.tl.codec.encode_int128()`

```python
encode_int128(value: int) -> bytes
```

Encode an unsigned 128-bit TL integer.

**Parameters:**

- **value** (<code>int</code>) – Integer in the inclusive range `0` through `2**128 - 1`.

**Returns:**

- <code>bytes</code> – Sixteen little-endian bytes.
