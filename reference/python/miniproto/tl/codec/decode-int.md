# miniproto.tl.codec.decode_int()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-int/

## `miniproto.tl.codec.decode_int()`

```python
decode_int(data: bytes | memoryview, offset: int = 0) -> tuple[int, int]
```

Decode a signed TL `int`.

**Parameters:**

- **data** (<code>bytes | memoryview</code>) – TL wire bytes.
- **offset** (<code>int</code>) – Starting byte offset, defaulting to `0`.

**Returns:**

- <code>tuple[int, int]</code> – Decoded integer and first unread offset.
