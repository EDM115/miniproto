# miniproto.crypto.native.sha256_digest()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/sha256-digest/

## `miniproto.crypto.native.sha256_digest()`

```python
sha256_digest(data: bytes) -> bytes
```

Compute a SHA-256 digest.

**Parameters:**

- **data** (<code>bytes</code>) – Input bytes to hash.

**Returns:**

- <code>bytes</code> – The 32-byte digest.

Uses the Python stdlib fallback even when Rust is loaded.
