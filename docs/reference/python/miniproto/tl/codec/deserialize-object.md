---
title: "miniproto.tl.codec.deserialize_object"
description: "Deserialize one generated TL object of an expected class."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.tl.codec.deserialize_object"
source_path: "src/miniproto/tl/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/tl/codec.py#L633"
aliases: ["miniproto.tl.deserialize_object"]
module: "miniproto.tl.codec"
---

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

- <code>[TLCodecError](/reference/python/miniproto/tl/codec/tlcodecerror/)</code> – If class metadata is invalid.
- <code>ValueError</code> – If a boxed constructor or field encoding is invalid, including `TLCodecError` from the generic path.
