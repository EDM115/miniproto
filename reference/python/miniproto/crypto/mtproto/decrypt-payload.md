# miniproto.crypto.mtproto.decrypt_payload()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/mtproto/decrypt-payload/

## `miniproto.crypto.mtproto.decrypt_payload()`

```python
decrypt_payload(auth_key: bytes, msg_key: bytes, ciphertext: BytesLike, *, client_to_server: bool = False) -> bytes
```

Verify an MTProto message key and decrypt its AES-IGE payload.

**Parameters:**

- **auth_key** (<code>bytes</code>) – Exactly 256 bytes of authorization-key material.
- **msg_key** (<code>bytes</code>) – The 16-byte packet message key.
- **ciphertext** (<code>BytesLike</code>) – Block-aligned AES-IGE ciphertext.
- **client_to_server** (<code>bool</code>) – Defaults to false because received packets normally use
the server-to-client derivation direction.

**Returns:**

- <code>bytes</code> – The complete plaintext, including MTProto padding.

**Raises:**

- <code>ValueError</code> – If lengths are invalid or the recomputed `msg_key` differs.

Message-key comparison occurs in the selected backend; this function does
not parse the plaintext envelope or authenticate arbitrary transport data.
