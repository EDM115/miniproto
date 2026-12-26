---
title: "miniproto.tl.codec.UnknownConstructorError"
description: "The wire constructor is absent from the pinned layer and built-in TL types."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.tl.codec.UnknownConstructorError"
source_path: "src/miniproto/tl/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/tl/codec.py#L38"
aliases: ["miniproto.tl.UnknownConstructorError"]
module: "miniproto.tl.codec"
---

## `miniproto.tl.codec.UnknownConstructorError`

```python
UnknownConstructorError(constructor_id: int, *, expected: int | None = None) -> None
```

Bases: <code>[TLCodecError](/reference/python/miniproto/tl/codec/tlcodecerror/)</code>

The wire constructor is absent from the pinned layer and built-in TL types.

**Attributes:**

- **constructor_id** – Unrecognized unsigned 32-bit identifier from the wire.

Record an unknown identifier, optionally with a concrete class's expected identifier.

**Parameters:**

- **constructor_id** (<code>int</code>) – Unrecognized unsigned wire identifier.
- **expected** (<code>int | None</code>) – Constructor required by a concrete class, if any.
