# miniproto.auth.key_exchange.compute_new_nonce_hash()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/compute-new-nonce-hash/

## `miniproto.auth.key_exchange.compute_new_nonce_hash()`

```python
compute_new_nonce_hash(new_nonce: int, auth_key: bytes, number: int) -> int
```

Compute Telegram's keyed new-nonce confirmation hash number 1, 2 or 3.

**Parameters:**

- **new_nonce** (<code>int</code>) – Fresh client nonce from the active exchange.
- **auth_key** (<code>bytes</code>) – Newly derived MTProto authorization key bytes.
- **number** (<code>int</code>) – Telegram confirmation-hash selector, restricted to 1, 2 or 3.

**Raises:**

- <code>ValueError</code> – If `number` is not a Telegram-defined confirmation index.
