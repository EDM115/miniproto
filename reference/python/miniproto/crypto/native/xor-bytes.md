# miniproto.crypto.native.xor_bytes()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/xor-bytes/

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
