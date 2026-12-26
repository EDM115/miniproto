# miniproto.tl.fast.materialize_empty_object()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/fast/materialize-empty-object/

## `miniproto.tl.fast.materialize_empty_object()`

```python
materialize_empty_object(constructor_id: object, expected_type: str | None = None) -> object
```

Resolve a native empty-object token to its generated TL instance.

**Parameters:**

- **constructor_id** (<code>object</code>) – Integer TL constructor identifier returned by native code.
- **expected_type** (<code>str | None</code>) – Optional schema result type of the field.

**Returns:**

- <code>object</code> – A newly constructed generated object with no TL fields.

**Raises:**

- <code>[TLCodecError](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/tlcodecerror.md)</code> – If the token is unknown, has fields or returns the wrong schema type.
