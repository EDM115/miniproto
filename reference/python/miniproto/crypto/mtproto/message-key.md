# miniproto.crypto.mtproto.message_key()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/mtproto/message-key/

## `miniproto.crypto.mtproto.message_key()`

```python
message_key(auth_key: bytes, plaintext_with_padding: BytesLike, *, client_to_server: bool = True) -> bytes
```

Derive the 16-byte MTProto 2.0 message key.

**Parameters:**

- **auth_key** (<code>bytes</code>) – Exactly 256 bytes of authorization-key material.
- **plaintext_with_padding** (<code>BytesLike</code>) – Complete plaintext including valid MTProto padding.
- **client_to_server** (<code>bool</code>) – Uses the client-to-server offset when true (the default);
false selects the server-to-client offset.

**Returns:**

- <code>bytes</code> – The direction-bound message key used for AES key and IV derivation.

**Raises:**

- <code>ValueError</code> – If `auth_key` has an invalid length.

This deterministic derivation does not validate the supplied padding; use
:func:`encrypt_payload` to create a complete encrypted payload.
