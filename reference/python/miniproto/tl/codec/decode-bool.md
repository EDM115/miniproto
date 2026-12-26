# miniproto.tl.codec.decode_bool()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-bool/

## `miniproto.tl.codec.decode_bool()`

```python
decode_bool(data: bytes | memoryview, offset: int = 0) -> tuple[bool, int]
```

Decode a TL `Bool` constructor.

**Parameters:**

- **data** (<code>bytes | memoryview</code>) – TL wire bytes.
- **offset** (<code>int</code>) – Starting byte offset, defaulting to `0`.

**Returns:**

- <code>tuple[bool, int]</code> – Boolean value and first unread offset.

**Raises:**

- <code>[TLCodecError](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/tlcodecerror.md)</code> – If the constructor is not a TL boolean.
