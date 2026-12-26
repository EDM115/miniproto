---
title: "miniproto.tl.codec.decode_object"
description: "Decode a primitive or generated TL object selected by its constructor."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.tl.codec.decode_object"
source_path: "src/miniproto/tl/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/tl/codec.py#L667"
aliases: ["miniproto.tl.decode_object"]
module: "miniproto.tl.codec"
---

## `miniproto.tl.codec.decode_object()`

```python
decode_object(data: bytes | memoryview, offset: int = 0, expected_type: str | None = None) -> tuple[Any, int]
```

Decode a primitive or generated TL object selected by its constructor.

**Parameters:**

- **data** (<code>bytes | memoryview</code>) – TL wire bytes.
- **offset** (<code>int</code>) – Starting byte offset, defaulting to `0`.
- **expected_type** (<code>str | None</code>) – Optional schema type for dispatch and validation. Only `!X` admits nested RPC requests.

**Returns:**

- <code>tuple[Any, int]</code> – Decoded value and first unread offset.

**Raises:**

- <code>[TLCodecError](/reference/python/miniproto/tl/codec/tlcodecerror/)</code> – If the constructor is unknown, untyped or incompatible with the expected type.
