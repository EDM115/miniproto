# miniproto.auth.key_exchange.RSAKey

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/rsakey/

## `miniproto.auth.key_exchange.RSAKey`

```python
RSAKey(modulus: int, exponent: int) -> None
```

Telegram RSA public key used to encrypt the `req_DH_params` payload.

**Parameters:**

- **modulus** (<code>int</code>) – RSA modulus as an unsigned integer.
- **exponent** (<code>int</code>) – RSA public exponent as an unsigned integer.

## Public members

- [`from_bytes()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/rsakey/from-bytes.md) — Create a key from unsigned big-endian modulus and exponent bytes.
