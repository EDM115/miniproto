# miniproto.crypto.mtproto.derive_aes_key_iv()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/mtproto/derive-aes-key-iv/

## `miniproto.crypto.mtproto.derive_aes_key_iv()`

```python
derive_aes_key_iv(auth_key: bytes, msg_key: bytes, *, client_to_server: bool = True) -> tuple[bytes, bytes]
```

Derive the AES-256 key and 32-byte IGE IV required by MTProto 2.0.

**Parameters:**

- **auth_key** (<code>bytes</code>) – Exactly 256 bytes of authorization-key material.
- **msg_key** (<code>bytes</code>) – Exactly 16 bytes produced for the same traffic direction.
- **client_to_server** (<code>bool</code>) – Selects the client-to-server offset by default; set false
for server-to-client traffic.

**Returns:**

- <code>tuple[bytes, bytes]</code> – A `(key, iv)` pair for AES-256-IGE.

**Raises:**

- <code>ValueError</code> – If the authorization key or message key has an invalid length.

Native and fallback implementations return the same key and IV for supported inputs.
