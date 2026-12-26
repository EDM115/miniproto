# miniproto.tl.codec.serialize_object()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/serialize-object/

## `miniproto.tl.codec.serialize_object()`

```python
serialize_object(obj: Any, *, boxed: bool = True) -> bytes
```

Serialize a generated TL object using its generated or generic metadata path.

**Parameters:**

- **obj** (<code>Any</code>) – Generated TL object instance.
- **boxed** (<code>bool</code>) – Include its constructor ID, defaulting to `True`.

**Returns:**

- <code>bytes</code> – TL wire representation of the object.

**Raises:**

- <code>[TLCodecError](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/tlcodecerror.md)</code> – If `obj` does not expose generated TL metadata.
