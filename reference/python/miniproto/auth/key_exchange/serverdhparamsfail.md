# miniproto.auth.key_exchange.ServerDHParamsFail

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/serverdhparamsfail/

## `miniproto.auth.key_exchange.ServerDHParamsFail`

```python
ServerDHParamsFail(nonce: int, server_nonce: int, new_nonce_hash: int) -> None
```

Decoded `server_DH_params_fail` response reporting a rejected request.

**Parameters:**

- **nonce** (<code>int</code>) – Client nonce echoed by Telegram.
- **server_nonce** (<code>int</code>) – Server nonce echoed by Telegram.
- **new_nonce_hash** (<code>int</code>) – Telegram confirmation hash for the rejected exchange.

## Public members

- [`deserialize_from()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/serverdhparamsfail/deserialize-from.md) — Decode fields following an already-consumed failure constructor ID.
- [`serialize()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/serverdhparamsfail/serialize.md) — Serialize the failed server-parameters wrapper.
