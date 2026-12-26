# miniproto.tl.fast.decode_fast()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/fast/decode-fast/

## `miniproto.tl.fast.decode_fast()`

```python
decode_fast(constructor_id: int, data: bytes | bytearray | memoryview, offset: int = 0, *, boxed: bool = True) -> tuple[tuple[object, ...], int] | None
```

Attempt native deserialization for a generated TL constructor.

**Parameters:**

- **constructor_id** (<code>int</code>) – Unsigned 32-bit TL constructor identifier.
- **data** (<code>bytes | bytearray | memoryview</code>) – Wire bytes. Mutable buffers and memoryviews use the Python path.
- **offset** (<code>int</code>) – Initial byte offset, defaulting to `0`.
- **boxed** (<code>bool</code>) – Whether the input includes a constructor identifier.

**Returns:**

- <code>tuple[tuple[object, ...], int] | None</code> – Decoded field values and next offset or `None` when no fast path applies.
