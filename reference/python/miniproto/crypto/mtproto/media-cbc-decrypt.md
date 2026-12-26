# miniproto.crypto.mtproto.media_cbc_decrypt()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/mtproto/media-cbc-decrypt/

## `miniproto.crypto.mtproto.media_cbc_decrypt()`

```python
media_cbc_decrypt(ciphertext: BytesLike, key: bytes, iv: bytes) -> bytes
```

Decrypt block-aligned AES-256-CBC media data without unpadding it.

**Parameters:**

- **ciphertext** (<code>BytesLike</code>) – Bytes whose length is a multiple of 16.
- **key** (<code>bytes</code>) – Exactly 32 bytes of AES-256 key material.
- **iv** (<code>bytes</code>) – Exactly 16 bytes of initialization value.

**Returns:**

- <code>bytes</code> – The raw decrypted bytes.

**Raises:**

- <code>ValueError</code> – If key/IV lengths or block alignment are invalid.

CBC does not authenticate the ciphertext. Validate integrity at the protocol layer.
