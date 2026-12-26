# miniproto.auth.key_exchange.public_rsa_fingerprint()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/public-rsa-fingerprint/

## `miniproto.auth.key_exchange.public_rsa_fingerprint()`

```python
public_rsa_fingerprint(key: RSAKey) -> int
```

Calculate Telegram's signed little-endian 64-bit RSA fingerprint.

**Parameters:**

- **key** (<code>[RSAKey](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/rsakey.md)</code>) – RSA public key whose minimal modulus and exponent are fingerprinted.
