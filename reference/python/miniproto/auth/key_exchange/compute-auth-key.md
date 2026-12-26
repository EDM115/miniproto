# miniproto.auth.key_exchange.compute_auth_key()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/compute-auth-key/

## `miniproto.auth.key_exchange.compute_auth_key()`

```python
compute_auth_key(*, g_a: int, b: int, dh_prime: int) -> bytes
```

Compute the 256-byte MTProto key from validated DH peer and private values.

**Parameters:**

- **g_a** (<code>int</code>) – Server DH public value as an integer.
- **b** (<code>int</code>) – Positive client DH private exponent.
- **dh_prime** (<code>int</code>) – DH modulus used for modular exponentiation.

**Raises:**

- <code>ValueError</code> – If the peer public value or private exponent is out of range.
