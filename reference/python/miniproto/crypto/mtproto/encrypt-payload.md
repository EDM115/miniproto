# miniproto.crypto.mtproto.encrypt_payload()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/mtproto/encrypt-payload/

## `miniproto.crypto.mtproto.encrypt_payload()`

```python
encrypt_payload(auth_key: bytes, plaintext: BytesLike, *, client_to_server: bool = True, padding: bytes | None = None) -> EncryptedPayload
```

Pad and AES-IGE-encrypt one MTProto payload.

**Parameters:**

- **auth_key** (<code>bytes</code>) – Exactly 256 bytes of authorization-key material.
- **plaintext** (<code>BytesLike</code>) – Unpadded MTProto payload bytes.
- **client_to_server** (<code>bool</code>) – Uses the client-to-server derivation direction by default.
- **padding** (<code>bytes | None</code>) – Optional caller-provided random padding.  If omitted, this wrapper
obtains the minimum compliant length from `os.urandom`.

**Returns:**

- <code>[EncryptedPayload](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/mtproto/encryptedpayload.md)</code> – The key identifier, message key and encrypted payload components.

**Raises:**

- <code>ValueError</code> – If key length, padding length (12 through 1024 bytes) or final
AES block alignment is invalid.

Callers supplying `padding` must make it unpredictable. Backend selection follows :mod:`miniproto.crypto.native` and preserves the output format.
