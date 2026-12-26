# miniproto.tl.codec.encode_vector()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/encode-vector/

## `miniproto.tl.codec.encode_vector()`

```python
encode_vector(values: Iterable[Any], item_type: str, *, boxed: bool = True) -> bytes
```

Encode a TL vector whose elements consume wire bytes.

**Parameters:**

- **values** (<code>Iterable[Any]</code>) – Items to serialize.
- **item_type** (<code>str</code>) – Schema type of each item.
- **boxed** (<code>bool</code>) – Whether the vector includes its constructor ID.

**Returns:**

- <code>bytes</code> – Vector constructor, item count and encoded items.

**Raises:**

- <code>[TLCodecError](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/tlcodecerror.md)</code> – If the element type has zero width, including an empty vector.
