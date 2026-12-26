# miniproto.auth.key_exchange.ClientDHInnerData

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/clientdhinnerdata/

## `miniproto.auth.key_exchange.ClientDHInnerData`

```python
ClientDHInnerData(nonce: int, server_nonce: int, retry_id: int, g_b: bytes) -> None
```

Client DH public value encrypted into `set_client_DH_params`.

**Parameters:**

- **nonce** (<code>int</code>) – Client nonce for the active exchange.
- **server_nonce** (<code>int</code>) – Server nonce for the active exchange.
- **retry_id** (<code>int</code>) – Zero on the first attempt, then the previous attempt's `auth_key_aux_hash`.
- **g_b** (<code>bytes</code>) – Fixed-width big-endian client DH public value.

## Public members

- [`serialize()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/clientdhinnerdata/serialize.md) — Serialize this client inner payload with its constructor ID.
