# miniproto.auth.key_exchange.derive_tmp_aes_key_iv()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/derive-tmp-aes-key-iv/

## `miniproto.auth.key_exchange.derive_tmp_aes_key_iv()`

```python
derive_tmp_aes_key_iv(new_nonce: int, server_nonce: int) -> tuple[bytes, bytes]
```

Derive the temporary AES-256-IGE key and IV defined by MTProto key exchange.

**Parameters:**

- **new_nonce** (<code>int</code>) – Fresh 256-bit client nonce for the active exchange.
- **server_nonce** (<code>int</code>) – 128-bit server nonce from `resPQ`.
