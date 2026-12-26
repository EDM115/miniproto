---
title: "miniproto.tl.fast.encode_fast"
description: "Attempt native serialization for a generated TL constructor."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.tl.fast.encode_fast"
source_path: "src/miniproto/tl/fast.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/tl/fast.py#L86"
module: "miniproto.tl.fast"
---

## `miniproto.tl.fast.encode_fast()`

```python
encode_fast(constructor_id: int, values: tuple[object, ...], *, boxed: bool = True) -> bytes | None
```

Attempt native serialization for a generated TL constructor.

**Parameters:**

- **constructor_id** (<code>int</code>) – Unsigned 32-bit TL constructor identifier.
- **values** (<code>tuple[object, ...]</code>) – Constructor field values in generated-field order.
- **boxed** (<code>bool</code>) – Whether the wire value includes its constructor identifier.

**Returns:**

- <code>bytes | None</code> – Encoded bytes when the native fast path accepts the constructor, otherwise `None`.
