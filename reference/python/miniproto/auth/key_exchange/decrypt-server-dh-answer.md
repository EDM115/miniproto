# miniproto.auth.key_exchange.decrypt_server_dh_answer()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/decrypt-server-dh-answer/

## `miniproto.auth.key_exchange.decrypt_server_dh_answer()`

```python
decrypt_server_dh_answer(encrypted_answer: bytes, *, new_nonce: int, server_nonce: int) -> ServerDHInnerData
```

Decrypt, integrity-check and decode Telegram's encrypted DH inner payload.

**Parameters:**

- **encrypted_answer** (<code>bytes</code>) – AES-IGE ciphertext returned in `server_DH_params_ok`.
- **new_nonce** (<code>int</code>) – Fresh client nonce used to derive the temporary cipher key.
- **server_nonce** (<code>int</code>) – Server nonce used to derive the temporary cipher key.

**Raises:**

- <code>ValueError</code> – If ciphertext is too short or no SHA-1-prefixed payload validates.
- <code>[TLCodecError](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/tlcodecerror.md)</code> – If the validated payload does not decode as server DH inner data.
