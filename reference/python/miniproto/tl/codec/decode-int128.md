# miniproto.tl.codec.decode_int128()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-int128/

## `miniproto.tl.codec.decode_int128()`

```python
decode_int128(data: bytes | memoryview, offset: int = 0) -> tuple[int, int]
```

Decode an unsigned 128-bit TL integer.

**Parameters:**

- **data** (<code>bytes | memoryview</code>) – TL wire bytes.
- **offset** (<code>int</code>) – Starting byte offset, defaulting to `0`.

**Returns:**

- <code>tuple[int, int]</code> – Decoded integer and first unread offset.
