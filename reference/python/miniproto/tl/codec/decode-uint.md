# miniproto.tl.codec.decode_uint()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-uint/

## `miniproto.tl.codec.decode_uint()`

```python
decode_uint(data: bytes | memoryview, offset: int = 0) -> tuple[int, int]
```

Decode an unsigned 32-bit TL value.

**Parameters:**

- **data** (<code>bytes | memoryview</code>) – TL wire bytes.
- **offset** (<code>int</code>) – Starting byte offset, defaulting to `0`.

**Returns:**

- <code>tuple[int, int]</code> – Decoded unsigned integer and first unread offset.
