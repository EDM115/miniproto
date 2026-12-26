# miniproto.auth.key_exchange.select_rsa_key()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/select-rsa-key/

## `miniproto.auth.key_exchange.select_rsa_key()`

```python
select_rsa_key(fingerprints: tuple[int, ...], keys: tuple[RSAKey, ...]) -> RSAKey
```

Select the first server-offered fingerprint present in trusted `keys`.

**Parameters:**

- **fingerprints** (<code>tuple[int, ...]</code>) – RSA fingerprints in the order advertised by the server.
- **keys** (<code>tuple[[RSAKey](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/rsakey.md), ...]</code>) – Trusted Telegram RSA public keys available to this client.

**Raises:**

- <code>ValueError</code> – If Telegram offers no trusted public-key fingerprint.
