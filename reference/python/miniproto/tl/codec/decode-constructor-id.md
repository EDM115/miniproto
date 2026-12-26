# miniproto.tl.codec.decode_constructor_id()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-constructor-id/

## `miniproto.tl.codec.decode_constructor_id()`

```python
decode_constructor_id(data: bytes | memoryview, offset: int = 0) -> tuple[int, int]
```

Decode an unsigned TL constructor identifier.

**Parameters:**

- **data** (<code>bytes | memoryview</code>) – TL wire bytes.
- **offset** (<code>int</code>) – Starting byte offset, defaulting to `0`.

**Returns:**

- <code>tuple[int, int]</code> – Constructor ID and first unread offset.
