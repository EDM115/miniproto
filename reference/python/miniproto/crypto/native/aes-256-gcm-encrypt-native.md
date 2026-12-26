# miniproto.crypto.native.aes_256_gcm_encrypt_native()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-gcm-encrypt-native/

## `miniproto.crypto.native.aes_256_gcm_encrypt_native()`

```python
aes_256_gcm_encrypt_native(plaintext: bytes, key: bytes, nonce: bytes, associated_data: bytes) -> bytes
```

Encrypt with the explicit compiled Rust AES-256-GCM capability.

**Parameters:**

- **plaintext** (<code>bytes</code>) – Bytes to protect.
- **key** (<code>bytes</code>) – Exactly 32 bytes of AES-256 key material.
- **nonce** (<code>bytes</code>) – A 12-byte nonce whose complete value is unique for this key.
- **associated_data** (<code>bytes</code>) – Authenticated but unencrypted bytes.

**Returns:**

- <code>bytes</code> – Ciphertext followed by the GCM tag.

**Raises:**

- <code>RuntimeError</code> – If native session AES-GCM is unavailable.
- <code>ValueError</code> – If cryptographic inputs are invalid.

Unlike :func:`aes_256_gcm_encrypt`, this never falls back.  It does not
manage nonce uniqueness or key lifetime.
