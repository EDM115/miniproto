# miniproto.auth.key_exchange.DHGenRetry

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/dhgenretry/

## `miniproto.auth.key_exchange.DHGenRetry`

```python
DHGenRetry(nonce: int, server_nonce: int, new_nonce_hash2: int) -> None
```

`dh_gen_retry` response containing the second new-nonce hash.

**Parameters:**

- **nonce** (<code>int</code>) – Client nonce echoed by Telegram.
- **server_nonce** (<code>int</code>) – Server nonce echoed by Telegram.
- **new_nonce_hash2** (<code>int</code>) – Second confirmation hash indicating Telegram requests a retry.
