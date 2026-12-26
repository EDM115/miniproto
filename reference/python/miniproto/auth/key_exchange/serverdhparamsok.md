# miniproto.auth.key_exchange.ServerDHParamsOk

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/serverdhparamsok/

## `miniproto.auth.key_exchange.ServerDHParamsOk`

```python
ServerDHParamsOk(nonce: int, server_nonce: int, encrypted_answer: bytes) -> None
```

Successful `server_DH_params_ok` wrapper for encrypted DH parameters.

**Parameters:**

- **nonce** (<code>int</code>) – Client nonce echoed by Telegram.
- **server_nonce** (<code>int</code>) – Server nonce echoed by Telegram.
- **encrypted_answer** (<code>bytes</code>) – Temporary-AES-IGE encrypted `server_DH_inner_data` bytes.

## Public members

- [`deserialize_from()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/serverdhparamsok/deserialize-from.md) — Decode fields following an already-consumed success constructor ID.
- [`serialize()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/serverdhparamsok/serialize.md) — Serialize the successful server-parameters wrapper.
