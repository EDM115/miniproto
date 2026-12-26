---
title: "miniproto.tl.codec.decode_double"
description: "Decode a TL ``double``."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.tl.codec.decode_double"
source_path: "src/miniproto/tl/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/tl/codec.py#L296"
aliases: ["miniproto.tl.decode_double"]
module: "miniproto.tl.codec"
---

## `miniproto.tl.codec.decode_double()`

```python
decode_double(data: bytes | memoryview, offset: int = 0) -> tuple[float, int]
```

Decode a TL `double`.

**Parameters:**

- **data** (<code>bytes | memoryview</code>) – TL wire bytes.
- **offset** (<code>int</code>) – Starting byte offset, defaulting to `0`.

**Returns:**

- <code>tuple[float, int]</code> – Decoded float and first unread offset.
