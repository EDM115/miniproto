# miniproto.tl.codec.decode_string()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-string/

## `miniproto.tl.codec.decode_string()`

```python
decode_string(data: bytes | memoryview, offset: int = 0) -> tuple[str, int]
```

Decode a UTF-8 TL string.

**Parameters:**

- **data** (<code>bytes | memoryview</code>) – TL wire bytes.
- **offset** (<code>int</code>) – Starting byte offset, defaulting to `0`.

**Returns:**

- <code>tuple[str, int]</code> – Decoded text and first unread offset.
