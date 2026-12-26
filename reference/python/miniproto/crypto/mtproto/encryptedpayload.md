# miniproto.crypto.mtproto.EncryptedPayload

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/mtproto/encryptedpayload/

## `miniproto.crypto.mtproto.EncryptedPayload`

```python
EncryptedPayload(auth_key_id: bytes, msg_key: bytes, ciphertext: bytes) -> None
```

MTProto payload components produced by :func:`encrypt_payload`.

**Attributes:**

- **auth_key_id** (<code>bytes</code>) – The trailing eight bytes of SHA-1 over the 256-byte auth key.
- **msg_key** (<code>bytes</code>) – The 16-byte direction-dependent MTProto message key.
- **ciphertext** (<code>bytes</code>) – AES-256-IGE ciphertext for the padded plaintext.
