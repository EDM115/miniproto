---
title: "miniproto.crypto.native.xor_bytes"
description: "Return the byte-wise XOR of equal-length inputs."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.crypto.native.xor_bytes"
source_path: "src/miniproto/crypto/native.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/crypto/native.py#L838"
aliases: ["miniproto.crypto.xor_bytes"]
module: "miniproto.crypto.native"
---

## `miniproto.crypto.native.xor_bytes()`

```python
xor_bytes(left: bytes, right: bytes) -> bytes
```

Return the byte-wise XOR of equal-length inputs.

**Parameters:**

- **left** (<code>bytes</code>) – First byte string.
- **right** (<code>bytes</code>) – Second byte string of the same length.

**Returns:**

- <code>bytes</code> – A byte string of that shared length.

**Raises:**

- <code>ValueError</code> – If the input lengths differ.

Uses the fallback's Python big-integer XOR implementation.
