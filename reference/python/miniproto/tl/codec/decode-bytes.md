# miniproto.tl.codec.decode_bytes()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-bytes/

## `miniproto.tl.codec.decode_bytes()`

```python
decode_bytes(data: bytes | memoryview, offset: int = 0) -> tuple[bytes, int]
```

Decode a TL length-prefixed byte string.

**Parameters:**

- **data** (<code>bytes | memoryview</code>) – TL wire bytes.
- **offset** (<code>int</code>) – Starting byte offset, defaulting to `0`.

**Returns:**

- <code>tuple[bytes, int]</code> – Decoded bytes and first unread offset.
