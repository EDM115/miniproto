# miniproto.tl.codec.decode_vector()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-vector/

## `miniproto.tl.codec.decode_vector()`

```python
decode_vector(data: bytes | memoryview, offset: int, item_type: str, *, boxed: bool = True) -> tuple[tuple[Any, ...], int]
```

Decode a TL vector whose elements consume wire bytes.

**Parameters:**

- **data** (<code>bytes | memoryview</code>) – TL wire bytes.
- **offset** (<code>int</code>) – Offset at the vector constructor.
- **item_type** (<code>str</code>) – Schema type of each item.
- **boxed** (<code>bool</code>) – Whether the vector includes its constructor ID.

**Returns:**

- <code>tuple[tuple[Any, ...], int]</code> – Decoded immutable item tuple and first unread offset.

**Raises:**

- <code>[TLCodecError](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/tlcodecerror.md)</code> – If the element type has zero width, including an empty vector.
- <code>ValueError</code> – If the constructor, count or element bytes are invalid, including `TLCodecError` from the generic path.
