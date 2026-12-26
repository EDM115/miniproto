# miniproto.auth.key_exchange.ServerDHInnerData

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/serverdhinnerdata/

## `miniproto.auth.key_exchange.ServerDHInnerData`

```python
ServerDHInnerData(nonce: int, server_nonce: int, g: int, dh_prime: bytes, g_a: bytes, server_time: int) -> None
```

Decoded plaintext DH parameters, validated separately by the key exchange.

**Parameters:**

- **nonce** (<code>int</code>) – Client nonce that must match the active exchange.
- **server_nonce** (<code>int</code>) – Server nonce that must match the active exchange.
- **g** (<code>int</code>) – Telegram DH generator.
- **dh_prime** (<code>bytes</code>) – Big-endian 2048-bit Telegram safe-prime modulus.
- **g_a** (<code>bytes</code>) – Big-endian server DH public value.
- **server_time** (<code>int</code>) – Server Unix time used to calculate client time offset.

## Public members

- [`deserialize()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/serverdhinnerdata/deserialize.md) — Decode a complete `server_DH_inner_data` payload.
- [`serialize()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/serverdhinnerdata/serialize.md) — Serialize this DH inner payload for protocol fixtures.
