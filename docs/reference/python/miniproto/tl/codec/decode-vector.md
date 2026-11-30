---
title: "miniproto.tl.codec.decode_vector"
description: "Decode a TL vector whose elements consume wire bytes."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.tl.codec.decode_vector"
source_path: "src/miniproto/tl/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/tl/codec.py#L313"
aliases: ["miniproto.tl.decode_vector"]
module: "miniproto.tl.codec"
---

## `miniproto.tl.codec.decode_vector`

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

- <code>[TLCodecError](/reference/python/miniproto/tl/codec/tlcodecerror/)</code> – If the element type is zero-width `true`, including an empty vector.
- <code>ValueError</code> – If the constructor, count or element bytes are invalid, including `TLCodecError` from the generic path.
