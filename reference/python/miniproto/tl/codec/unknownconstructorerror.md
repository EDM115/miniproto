# miniproto.tl.codec.UnknownConstructorError

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/unknownconstructorerror/

## `miniproto.tl.codec.UnknownConstructorError`

```python
UnknownConstructorError(constructor_id: int, *, expected: int | None = None) -> None
```

Bases: <code>[TLCodecError](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/tlcodecerror.md)</code>

The wire constructor is absent from the pinned layer and built-in TL types.

**Attributes:**

- **constructor_id** – Unrecognized unsigned 32-bit identifier from the wire.

Record an unknown identifier, optionally with a concrete class's expected identifier.

**Parameters:**

- **constructor_id** (<code>int</code>) – Unrecognized unsigned wire identifier.
- **expected** (<code>int | None</code>) – Constructor required by a concrete class, if any.
