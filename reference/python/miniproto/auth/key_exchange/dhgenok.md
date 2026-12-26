# miniproto.auth.key_exchange.DHGenOk

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/dhgenok/

## `miniproto.auth.key_exchange.DHGenOk`

```python
DHGenOk(nonce: int, server_nonce: int, new_nonce_hash1: int) -> None
```

`dh_gen_ok` response containing the first new-nonce hash.

**Parameters:**

- **nonce** (<code>int</code>) – Client nonce echoed by Telegram.
- **server_nonce** (<code>int</code>) – Server nonce echoed by Telegram.
- **new_nonce_hash1** (<code>int</code>) – Expected first confirmation hash for the new authorization key.
