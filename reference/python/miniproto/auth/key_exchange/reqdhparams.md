# miniproto.auth.key_exchange.ReqDHParams

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/reqdhparams/

## `miniproto.auth.key_exchange.ReqDHParams`

```python
ReqDHParams(nonce: int, server_nonce: int, p: bytes, q: bytes, public_key_fingerprint: int, encrypted_data: bytes) -> None
```

Serialized `req_DH_params` request containing RSA-encrypted inner data.

**Parameters:**

- **nonce** (<code>int</code>) – Client nonce from the initial `req_pq_multi` request.
- **server_nonce** (<code>int</code>) – Server nonce returned by `resPQ`.
- **p** (<code>bytes</code>) – First factor of Telegram's `pq` challenge.
- **q** (<code>bytes</code>) – Second factor of Telegram's `pq` challenge.
- **public_key_fingerprint** (<code>int</code>) – Signed fingerprint identifying the selected server RSA key.
- **encrypted_data** (<code>bytes</code>) – RSA_PAD ciphertext of :class:`PQInnerDataDC` bytes.

## Public members

- [`serialize()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/reqdhparams/serialize.md) — Serialize the request with the selected server-key fingerprint.
