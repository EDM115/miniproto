# miniproto.media.cdn.decrypt_cdn_chunk()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/decrypt-cdn-chunk/

## `miniproto.media.cdn.decrypt_cdn_chunk()`

```python
decrypt_cdn_chunk(data: bytes, *, key: bytes, iv: bytes, offset: int = 0) -> bytes
```

Decrypt a CDN ciphertext range with the counter aligned to its file offset.

**Parameters:**

- **data** (<code>bytes</code>) – Ciphertext bytes for a contiguous CDN response, immutable buffers are not zeroized.
- **key** (<code>bytes</code>) – Exactly 32 bytes of AES key material, immutable buffers are not zeroized.
- **iv** (<code>bytes</code>) – Exactly 16 bytes, the first 12 form the counter prefix and the final four are replaced with `offset // 16`. Immutable buffers are not zeroized.
- **offset** (<code>int</code>) – Non-negative file byte offset of `data`, defaults to `0`, its block index must fit in 32 bits.

**Returns:**

- <code>bytes</code> – Plaintext bytes of the same length as `data`.

**Raises:**

- <code>ValueError</code> – `key`, `iv` or `offset` violates CDN cryptographic constraints.
