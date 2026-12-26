# miniproto.tl.codec.decode_int256()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-int256/

## `miniproto.tl.codec.decode_int256()`

```python
decode_int256(data: bytes | memoryview, offset: int = 0) -> tuple[int, int]
```

Decode an unsigned 256-bit TL integer.

**Parameters:**

- **data** (<code>bytes | memoryview</code>) – TL wire bytes.
- **offset** (<code>int</code>) – Starting byte offset, defaulting to `0`.

**Returns:**

- <code>tuple[int, int]</code> – Decoded integer and first unread offset.
