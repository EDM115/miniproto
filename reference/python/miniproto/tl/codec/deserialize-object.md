# miniproto.tl.codec.deserialize_object()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/deserialize-object/

## `miniproto.tl.codec.deserialize_object()`

```python
deserialize_object(cls: type[TLObjectT], data: bytes | memoryview, offset: int = 0, *, boxed: bool = True) -> tuple[TLObjectT, int]
```

Deserialize one generated TL object of an expected class.

**Parameters:**

- **cls** (<code>type[TLObjectT]</code>) – Generated class defining constructor and field metadata.
- **data** (<code>bytes | memoryview</code>) – TL wire bytes.
- **offset** (<code>int</code>) – Starting byte offset, defaulting to `0`.
- **boxed** (<code>bool</code>) – Whether input begins with a constructor ID.

**Returns:**

- <code>tuple[TLObjectT, int]</code> – Object instance and first unread offset.

**Raises:**

- <code>[TLCodecError](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/tlcodecerror.md)</code> – If class metadata is invalid.
- <code>ValueError</code> – If a boxed constructor or field encoding is invalid, including `TLCodecError` from the generic path.
