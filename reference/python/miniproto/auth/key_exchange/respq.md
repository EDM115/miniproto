# miniproto.auth.key_exchange.ResPQ

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/respq/

## `miniproto.auth.key_exchange.ResPQ`

```python
ResPQ(nonce: int, server_nonce: int, pq: bytes, server_public_key_fingerprints: tuple[int, ...]) -> None
```

Decoded `resPQ` response received at the start of key exchange.

**Parameters:**

- **nonce** (<code>int</code>) – Client nonce echoed by Telegram.
- **server_nonce** (<code>int</code>) – Server's random 128-bit nonce.
- **pq** (<code>bytes</code>) – Big-endian composite factorization challenge.
- **server_public_key_fingerprints** (<code>tuple[int, ...]</code>) – RSA key fingerprints offered by the server.

## Public members

- [`deserialize()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/respq/deserialize.md) — Decode a complete `resPQ` payload.
- [`serialize()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/respq/serialize.md) — Serialize this response layout for protocol tests and fixtures.
