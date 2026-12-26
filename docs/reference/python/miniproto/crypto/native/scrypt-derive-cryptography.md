---
title: "miniproto.crypto.native.scrypt_derive_cryptography"
description: "Derive Scrypt key material with the explicit ``cryptography`` backend."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.crypto.native.scrypt_derive_cryptography"
source_path: "src/miniproto/crypto/native.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/crypto/native.py#L1155"
aliases: ["miniproto.crypto.scrypt_derive_cryptography"]
module: "miniproto.crypto.native"
---

## `miniproto.crypto.native.scrypt_derive_cryptography()`

```python
scrypt_derive_cryptography(password: bytes, salt: bytes, n: int, r: int, p: int, length: int) -> bytes
```

Derive Scrypt key material with the explicit `cryptography` backend.

**Parameters:**

- **password** (<code>bytes</code>) – Secret input bytes.
- **salt** (<code>bytes</code>) – Caller-selected salt bytes.
- **n** (<code>int</code>) – Power-of-two CPU/memory cost.
- **r** (<code>int</code>) – Block-size cost parameter.
- **p** (<code>int</code>) – Parallelization cost parameter.
- **length** (<code>int</code>) – Requested output length.

**Returns:**

- <code>bytes</code> – Derived key bytes.

**Raises:**

- <code>ValueError</code> – If the backend rejects the Scrypt parameters.

This bypasses Rust while retaining the public parameter and resource limits;
salt generation and secret lifetime remain caller-owned.
