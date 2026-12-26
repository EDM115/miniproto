# miniproto.auth.key_exchange.rsa_pad()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/rsa-pad/

## `miniproto.auth.key_exchange.rsa_pad()`

```python
rsa_pad(data: bytes, key: RSAKey, *, random_bytes: Callable[[int], bytes] | None = None) -> bytes
```

Apply Telegram's randomized RSA_PAD encryption to a small inner payload.

**Parameters:**

- **data** (<code>bytes</code>) – Plaintext inner data no longer than 144 bytes.
- **key** (<code>[RSAKey](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/rsakey.md)</code>) – Trusted server RSA public key.
- **random_bytes** (<code>Callable[[int], bytes] | None</code>) – Secure random source for padding and temporary AES key material.

**Returns:**

- <code>bytes</code> – A 256-byte RSA ciphertext below the server modulus.

**Raises:**

- <code>ValueError</code> – If the input is oversized or no valid padded integer is produced in 32 attempts.
