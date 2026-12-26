# miniproto.crypto.native.aes_256_cbc_decrypt()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-cbc-decrypt/

## `miniproto.crypto.native.aes_256_cbc_decrypt()`

```python
aes_256_cbc_decrypt(ciphertext: BytesLike, key: bytes, iv: bytes) -> bytes
```

Decrypt block-aligned AES-256-CBC bytes without unpadding.

**Parameters:**

- **ciphertext** (<code>BytesLike</code>) – Bytes whose length is a multiple of 16.
- **key** (<code>bytes</code>) – Exactly 32 bytes of AES-256 key material.
- **iv** (<code>bytes</code>) – Exactly 16 bytes of initialization value.

**Returns:**

- <code>bytes</code> – Raw plaintext equal in length to `ciphertext`.

**Raises:**

- <code>ValueError</code> – If key/IV lengths or block alignment are invalid.

This operation does not authenticate ciphertext or validate a padding scheme;
callers must supply the applicable integrity and decoding checks. Rust handles decryption when available.
