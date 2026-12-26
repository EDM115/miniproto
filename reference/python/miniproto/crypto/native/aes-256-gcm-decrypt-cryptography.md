# miniproto.crypto.native.aes_256_gcm_decrypt_cryptography()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-gcm-decrypt-cryptography/

## `miniproto.crypto.native.aes_256_gcm_decrypt_cryptography()`

```python
aes_256_gcm_decrypt_cryptography(ciphertext_and_tag: bytes, key: bytes, nonce: bytes, associated_data: bytes) -> bytes
```

Authenticate and decrypt through the explicit `cryptography` AES-GCM path.

**Parameters:**

- **ciphertext_and_tag** (<code>bytes</code>) – Ciphertext with its authentication tag.
- **key** (<code>bytes</code>) – AES-256 key material accepted by `cryptography`.
- **nonce** (<code>bytes</code>) – The nonce used during encryption.
- **associated_data** (<code>bytes</code>) – Exact associated data used during encryption.

**Returns:**

- <code>bytes</code> – Verified plaintext.

**Raises:**

- <code>ValueError</code> – If inputs are rejected or GCM authentication fails.

Uses `cryptography` directly and normalizes authentication failures to `ValueError`.
