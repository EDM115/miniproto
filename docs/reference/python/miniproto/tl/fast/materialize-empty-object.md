---
title: "miniproto.tl.fast.materialize_empty_object"
description: "Resolve a native empty-object token to its generated TL instance."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.tl.fast.materialize_empty_object"
source_path: "src/miniproto/tl/fast.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/tl/fast.py#L138"
module: "miniproto.tl.fast"
---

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

- <code>[TLCodecError](/reference/python/miniproto/tl/codec/tlcodecerror/)</code> – If the token is unknown, has fields or returns the wrong schema type.
