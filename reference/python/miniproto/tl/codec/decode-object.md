# miniproto.tl.codec.decode_object()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-object/

## `miniproto.tl.codec.decode_object()`

```python
decode_object(data: bytes | memoryview, offset: int = 0, expected_type: str | None = None) -> tuple[Any, int]
```

Decode a primitive or generated TL object selected by its constructor.

**Parameters:**

- **data** (<code>bytes | memoryview</code>) – TL wire bytes.
- **offset** (<code>int</code>) – Starting byte offset, defaulting to `0`.
- **expected_type** (<code>str | None</code>) – Optional schema type for dispatch and validation. Only `!X` admits nested RPC requests.

**Returns:**

- <code>tuple[Any, int]</code> – Decoded value and first unread offset.

**Raises:**

- <code>[TLCodecError](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/tlcodecerror.md)</code> – If the constructor is unknown, untyped or incompatible with the expected type.
