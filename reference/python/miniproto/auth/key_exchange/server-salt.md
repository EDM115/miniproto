# miniproto.auth.key_exchange.server_salt()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/server-salt/

## `miniproto.auth.key_exchange.server_salt()`

```python
server_salt(new_nonce: int, server_nonce: int) -> int
```

Derive the MTProto server salt by XORing the first nonce bytes.

**Parameters:**

- **new_nonce** (<code>int</code>) – Fresh client nonce from the active exchange.
- **server_nonce** (<code>int</code>) – Server nonce from the active exchange.
