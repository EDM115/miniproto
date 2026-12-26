# miniproto.crypto.native.aes_256_ige_decrypt()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-ige-decrypt/

## `miniproto.crypto.native.aes_256_ige_decrypt()`

```python
aes_256_ige_decrypt(ciphertext: bytes, key: bytes, iv: bytes) -> bytes
```

Decrypt block-aligned AES-256-IGE bytes.

**Parameters:**

- **ciphertext** (<code>bytes</code>) – Bytes whose length is a multiple of 16.
- **key** (<code>bytes</code>) – Exactly 32 bytes of AES-256 key material.
- **iv** (<code>bytes</code>) – Exactly 32 bytes in IGE chaining order.

**Returns:**

- <code>bytes</code> – Raw plaintext equal in length to `ciphertext`.

**Raises:**

- <code>ValueError</code> – If key/IV lengths or block alignment are invalid.

Decryption alone does not authenticate arbitrary ciphertext; the MTProto
message-key verification wrapper provides the construction-specific check.
