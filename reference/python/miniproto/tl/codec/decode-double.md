# miniproto.tl.codec.decode_double()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-double/

## `miniproto.tl.codec.decode_double()`

```python
decode_double(data: bytes | memoryview, offset: int = 0) -> tuple[float, int]
```

Decode a TL `double`.

**Parameters:**

- **data** (<code>bytes | memoryview</code>) – TL wire bytes.
- **offset** (<code>int</code>) – Starting byte offset, defaulting to `0`.

**Returns:**

- <code>tuple[float, int]</code> – Decoded float and first unread offset.
