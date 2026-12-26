# miniproto.crypto.native.aes_256_gcm_encrypt()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-gcm-encrypt/

## `miniproto.crypto.native.aes_256_gcm_encrypt()`

```python
aes_256_gcm_encrypt(plaintext: bytes, key: bytes, nonce: bytes, associated_data: bytes) -> bytes
```

Encrypt and authenticate session bytes with AES-256-GCM.

**Parameters:**

- **plaintext** (<code>bytes</code>) – Bytes to protect.
- **key** (<code>bytes</code>) – Exactly 32 bytes of AES-256 key material.
- **nonce** (<code>bytes</code>) – Exactly 12 bytes and unique for this key.
- **associated_data** (<code>bytes</code>) – Authenticated but unencrypted bytes.

**Returns:**

- <code>bytes</code> – Ciphertext followed by the 16-byte GCM authentication tag.

**Raises:**

- <code>ValueError</code> – If the key or nonce is invalid or the backend rejects
encryption.

Uses Rust only when that optional session-crypto symbol exists; otherwise
uses `cryptography`.  Both routes preserve the same wire result.  Nonce
uniqueness remains a caller requirement and is not tracked here.
