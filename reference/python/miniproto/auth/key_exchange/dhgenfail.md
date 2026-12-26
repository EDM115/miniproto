# miniproto.auth.key_exchange.DHGenFail

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/dhgenfail/

## `miniproto.auth.key_exchange.DHGenFail`

```python
DHGenFail(nonce: int, server_nonce: int, new_nonce_hash3: int) -> None
```

`dh_gen_fail` response containing the third new-nonce hash.

**Parameters:**

- **nonce** (<code>int</code>) – Client nonce echoed by Telegram.
- **server_nonce** (<code>int</code>) – Server nonce echoed by Telegram.
- **new_nonce_hash3** (<code>int</code>) – Failure confirmation hash for the rejected key exchange.
