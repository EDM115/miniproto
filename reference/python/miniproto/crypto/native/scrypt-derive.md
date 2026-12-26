# miniproto.crypto.native.scrypt_derive()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/scrypt-derive/

## `miniproto.crypto.native.scrypt_derive()`

```python
scrypt_derive(password: bytes, salt: bytes, n: int, r: int, p: int, length: int) -> bytes
```

Derive key material with Scrypt through the available session backend.

**Parameters:**

- **password** (<code>bytes</code>) – Secret input bytes.
- **salt** (<code>bytes</code>) – Caller-selected salt bytes.
- **n** (<code>int</code>) – CPU/memory cost, which must be a power of two greater than one.
- **r** (<code>int</code>) – Block-size cost parameter.
- **p** (<code>int</code>) – Parallelization cost parameter.
- **length** (<code>int</code>) – Requested output length.

**Returns:**

- <code>bytes</code> – The derived key bytes.

**Raises:**

- <code>ValueError</code> – If Scrypt parameters or output length are rejected.

Uses native Scrypt only when the optional symbol exists, otherwise
`cryptography`. Every route enforces the same 256 MiB memory estimate and
1 GiB aggregate work estimate before entering either backend.
