---
title: "miniproto.mtproto.codec.encode_get_future_salts"
description: "Encode an MTProto ``get_future_salts`` request."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.mtproto.codec.encode_get_future_salts"
source_path: "src/miniproto/mtproto/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/mtproto/codec.py#L1024"
aliases: ["miniproto.mtproto.encode_get_future_salts"]
module: "miniproto.mtproto.codec"
---

## `miniproto.mtproto.codec.encode_get_future_salts()`

```python
encode_get_future_salts(num: int) -> bytes
```

Encode an MTProto `get_future_salts` request.

**Parameters:**

- **num** (<code>int</code>) – Maximum number of future salts, from 1 through 64.

**Raises:**

- <code>ValueError</code> – If the requested count lies outside the protocol range.
