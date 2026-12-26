# miniproto.crypto.native.aes_256_gcm_encrypt_cryptography()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-gcm-encrypt-cryptography/

## `miniproto.crypto.native.aes_256_gcm_encrypt_cryptography()`

```python
aes_256_gcm_encrypt_cryptography(plaintext: bytes, key: bytes, nonce: bytes, associated_data: bytes) -> bytes
```

Encrypt and authenticate with the explicit `cryptography` AES-GCM path.

**Parameters:**

- **plaintext** (<code>bytes</code>) – Bytes to protect.
- **key** (<code>bytes</code>) – AES-256 key material accepted by `cryptography`.
- **nonce** (<code>bytes</code>) – Nonce bytes accepted by `cryptography`; use a unique 12-byte nonce
for interoperable native parity.
- **associated_data** (<code>bytes</code>) – Authenticated but unencrypted bytes.

**Returns:**

- <code>bytes</code> – Ciphertext with its appended authentication tag.

**Raises:**

- <code>ValueError</code> – If `cryptography` rejects the inputs.

This explicitly bypasses Rust.  It does not track nonce reuse or clear secret
buffers.
