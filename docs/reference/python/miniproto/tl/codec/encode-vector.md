---
title: "miniproto.tl.codec.encode_vector"
description: "Encode a TL vector whose elements consume wire bytes."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.tl.codec.encode_vector"
source_path: "src/miniproto/tl/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/tl/codec.py#L284"
aliases: ["miniproto.tl.encode_vector"]
module: "miniproto.tl.codec"
---

## `miniproto.tl.codec.encode_vector`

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

- <code>[TLCodecError](/reference/python/miniproto/tl/codec/tlcodecerror/)</code> – If the element type is zero-width `true`, including an empty vector.
