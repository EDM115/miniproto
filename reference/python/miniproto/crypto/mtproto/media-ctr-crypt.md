# miniproto.crypto.mtproto.media_ctr_crypt()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/mtproto/media-ctr-crypt/

## `miniproto.crypto.mtproto.media_ctr_crypt()`

```python
media_ctr_crypt(data: BytesLike, key: bytes, iv: bytes) -> bytes
```

Apply AES-256-CTR to CDN/media bytes.

**Parameters:**

- **data** (<code>BytesLike</code>) – Bytes to encrypt or decrypt; CTR uses the same operation both ways.
- **key** (<code>bytes</code>) – Exactly 32 bytes of AES-256 key material.
- **iv** (<code>bytes</code>) – Exactly 16 bytes of counter/initialization value.

**Returns:**

- <code>bytes</code> – Transformed bytes of the same length as `data`.

**Raises:**

- <code>ValueError</code> – If the key or IV length is invalid.

Reusing a key/IV pair across distinct plaintexts is unsafe; this wrapper does
not track nonce reuse.  Dispatch can prefer the C-backed fallback when
`cryptography` is installed for the benchmarked media path.
