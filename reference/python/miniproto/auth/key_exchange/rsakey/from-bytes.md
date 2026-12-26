# miniproto.auth.key_exchange.RSAKey.from_bytes()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/rsakey/from-bytes/

## `miniproto.auth.key_exchange.RSAKey.from_bytes()`

```python
from_bytes(modulus: bytes, exponent: bytes) -> Self
```

Create a key from unsigned big-endian modulus and exponent bytes.

**Parameters:**

- **modulus** (<code>bytes</code>) – Big-endian unsigned RSA modulus bytes.
- **exponent** (<code>bytes</code>) – Big-endian unsigned RSA public exponent bytes.
