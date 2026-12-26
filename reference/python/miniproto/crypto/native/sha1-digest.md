# miniproto.crypto.native.sha1_digest()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/sha1-digest/

## `miniproto.crypto.native.sha1_digest()`

```python
sha1_digest(data: bytes) -> bytes
```

Compute a SHA-1 digest for MTProto compatibility.

**Parameters:**

- **data** (<code>bytes</code>) – Input bytes to hash.

**Returns:**

- <code>bytes</code> – The 20-byte digest.

Uses the C-backed stdlib fallback even when Rust is loaded. SHA-1 is required by MTProto's protocol derivations.
