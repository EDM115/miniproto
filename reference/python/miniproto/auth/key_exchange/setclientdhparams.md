# miniproto.auth.key_exchange.SetClientDHParams

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/setclientdhparams/

## `miniproto.auth.key_exchange.SetClientDHParams`

```python
SetClientDHParams(nonce: int, server_nonce: int, encrypted_data: bytes) -> None
```

Serialized `set_client_DH_params` request carrying AES-IGE ciphertext.

**Parameters:**

- **nonce** (<code>int</code>) – Client nonce for the active exchange.
- **server_nonce** (<code>int</code>) – Server nonce for the active exchange.
- **encrypted_data** (<code>bytes</code>) – Temporary-AES-IGE encrypted client DH inner payload.

## Public members

- [`serialize()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/setclientdhparams/serialize.md) — Serialize the encrypted client DH parameters request.
