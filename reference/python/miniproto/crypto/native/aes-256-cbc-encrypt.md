# miniproto.crypto.native.aes_256_cbc_encrypt()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-cbc-encrypt/

## `miniproto.crypto.native.aes_256_cbc_encrypt()`

```python
aes_256_cbc_encrypt(plaintext: bytes, key: bytes, iv: bytes) -> bytes
```

Encrypt block-aligned bytes with AES-256-CBC.

**Parameters:**

- **plaintext** (<code>bytes</code>) – Bytes whose length is a multiple of 16; no padding is added.
- **key** (<code>bytes</code>) – Exactly 32 bytes of AES-256 key material.
- **iv** (<code>bytes</code>) – Exactly 16 bytes of initialization value.

**Returns:**

- <code>bytes</code> – Ciphertext equal in length to `plaintext`.

**Raises:**

- <code>ValueError</code> – If key/IV lengths or block alignment are invalid.

The caller owns padding and IV uniqueness.  CBC has no authenticity here;
dispatch uses Rust for small inputs and prefers `cryptography` for larger ones when installed.
