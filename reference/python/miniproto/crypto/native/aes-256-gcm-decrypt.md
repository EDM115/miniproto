# miniproto.crypto.native.aes_256_gcm_decrypt()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-gcm-decrypt/

## `miniproto.crypto.native.aes_256_gcm_decrypt()`

```python
aes_256_gcm_decrypt(ciphertext_and_tag: bytes, key: bytes, nonce: bytes, associated_data: bytes) -> bytes
```

Authenticate and decrypt AES-256-GCM session bytes.

**Parameters:**

- **ciphertext_and_tag** (<code>bytes</code>) – Ciphertext with its appended 16-byte GCM tag.
- **key** (<code>bytes</code>) – Exactly 32 bytes of AES-256 key material.
- **nonce** (<code>bytes</code>) – Exactly 12 bytes used for encryption.
- **associated_data** (<code>bytes</code>) – The exact authenticated but unencrypted bytes.

**Returns:**

- <code>bytes</code> – Verified plaintext.

**Raises:**

- <code>ValueError</code> – If the key/nonce is invalid or tag authentication fails.

Uses Rust when its optional session-crypto capability is available, otherwise `cryptography`.
