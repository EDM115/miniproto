# miniproto.crypto.native.aes_256_ige_encrypt()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-ige-encrypt/

## `miniproto.crypto.native.aes_256_ige_encrypt()`

```python
aes_256_ige_encrypt(plaintext: bytes, key: bytes, iv: bytes) -> bytes
```

Encrypt block-aligned bytes with AES-256-IGE.

**Parameters:**

- **plaintext** (<code>bytes</code>) – Bytes whose length is a multiple of 16; no padding is added.
- **key** (<code>bytes</code>) – Exactly 32 bytes of AES-256 key material.
- **iv** (<code>bytes</code>) – Exactly 32 bytes: previous ciphertext followed by previous plaintext.

**Returns:**

- <code>bytes</code> – Ciphertext equal in length to `plaintext`.

**Raises:**

- <code>ValueError</code> – If key/IV lengths or block alignment are invalid.

This selects the loaded backend.  IGE supplies no standalone authentication;
use it only in the MTProto construction that defines its integrity checks.
