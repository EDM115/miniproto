---
title: "miniproto.auth.key_exchange.select_rsa_key"
description: "Select the first server-offered fingerprint present in trusted ``keys``."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.auth.key_exchange.select_rsa_key"
source_path: "src/miniproto/auth/key_exchange.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/key_exchange.py#L845"
aliases: ["miniproto.auth.select_rsa_key"]
module: "miniproto.auth.key_exchange"
---

## `miniproto.auth.key_exchange.select_rsa_key()`

```python
select_rsa_key(fingerprints: tuple[int, ...], keys: tuple[RSAKey, ...]) -> RSAKey
```

Select the first server-offered fingerprint present in trusted `keys`.

**Parameters:**

- **fingerprints** (<code>tuple[int, ...]</code>) – RSA fingerprints in the order advertised by the server.
- **keys** (<code>tuple[[RSAKey](/reference/python/miniproto/auth/key_exchange/rsakey/), ...]</code>) – Trusted Telegram RSA public keys available to this client.

**Raises:**

- <code>ValueError</code> – If Telegram offers no trusted public-key fingerprint.
