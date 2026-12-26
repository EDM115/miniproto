# miniproto.auth.key_exchange.ReqPQMulti

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/reqpqmulti/

## `miniproto.auth.key_exchange.ReqPQMulti`

```python
ReqPQMulti(nonce: int) -> None
```

Serialized `req_pq_multi` request carrying a client nonce.

**Parameters:**

- **nonce** (<code>int</code>) – Random 128-bit client nonce.

## Public members

- [`serialize()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/reqpqmulti/serialize.md) — Serialize the request using Telegram's MTProto constructor layout.
