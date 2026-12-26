# miniproto.crypto.mtproto.auth_key_id()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/mtproto/auth-key-id/

## `miniproto.crypto.mtproto.auth_key_id()`

```python
auth_key_id(auth_key: bytes) -> bytes
```

Return the MTProto auth-key identifier.

**Parameters:**

- **auth_key** (<code>bytes</code>) – Exactly 256 bytes of MTProto authorization-key material.

**Returns:**

- <code>bytes</code> – The eight-byte SHA-1-derived key identifier.

**Raises:**

- <code>ValueError</code> – If `auth_key` is not exactly 256 bytes.

Uses the C-backed Python SHA-1 path selected by :func:`mtproto_auth_key_id`.
