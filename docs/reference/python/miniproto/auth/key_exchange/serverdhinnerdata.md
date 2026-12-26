---
title: "miniproto.auth.key_exchange.ServerDHInnerData"
description: "Decoded plaintext DH parameters, validated separately by the key exchange."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.auth.key_exchange.ServerDHInnerData"
source_path: "src/miniproto/auth/key_exchange.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/key_exchange.py#L306"
aliases: ["miniproto.auth.ServerDHInnerData"]
module: "miniproto.auth.key_exchange"
---

## `miniproto.auth.key_exchange.ServerDHInnerData`

```python
ServerDHInnerData(nonce: int, server_nonce: int, g: int, dh_prime: bytes, g_a: bytes, server_time: int) -> None
```

Decoded plaintext DH parameters, validated separately by the key exchange.

**Parameters:**

- **nonce** (<code>int</code>) – Client nonce that must match the active exchange.
- **server_nonce** (<code>int</code>) – Server nonce that must match the active exchange.
- **g** (<code>int</code>) – Telegram DH generator.
- **dh_prime** (<code>bytes</code>) – Big-endian 2048-bit Telegram safe-prime modulus.
- **g_a** (<code>bytes</code>) – Big-endian server DH public value.
- **server_time** (<code>int</code>) – Server Unix time used to calculate client time offset.

## Public members

- [`deserialize()`](/reference/python/miniproto/auth/key_exchange/serverdhinnerdata/deserialize/) — Decode a complete `server_DH_inner_data` payload.
- [`serialize()`](/reference/python/miniproto/auth/key_exchange/serverdhinnerdata/serialize/) — Serialize this DH inner payload for protocol fixtures.
