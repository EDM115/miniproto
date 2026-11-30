---
title: "miniproto.auth.key_exchange.AuthKeyExchange.create_auth_key"
description: "Execute one complete Telegram authorization-key exchange."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.auth.key_exchange.AuthKeyExchange.create_auth_key"
source_path: "src/miniproto/auth/key_exchange.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/key_exchange.py#L517"
aliases: ["miniproto.AuthKeyExchange.create_auth_key","miniproto.auth.AuthKeyExchange.create_auth_key"]
module: "miniproto.auth.key_exchange"
---

## `miniproto.auth.key_exchange.AuthKeyExchange.create_auth_key`

```python
create_auth_key() -> AuthKeyExchangeResult
```

Execute one complete Telegram authorization-key exchange.

Validate nonces, the trusted RSA fingerprint, encrypted server DH data, the DH group and public values before accepting `new_nonce_hash1`. A verified `dh_gen_retry` starts another DH attempt with a fresh private exponent, up to six attempts in total.

**Returns:**

- <code>[AuthKeyExchangeResult](/reference/python/miniproto/auth/key_exchange/authkeyexchangeresult/)</code> – The new MTProto authorization key, its key ID, server salt, time offset and DC ID.

**Raises:**

- <code>ValueError</code> – If any Telegram handshake proof, nonce, key, DH parameter or final confirmation is invalid.
- <code>[TLCodecError](/reference/python/miniproto/tl/codec/tlcodecerror/)</code> – If a handshake payload has an unexpected constructor or malformed encoding.
