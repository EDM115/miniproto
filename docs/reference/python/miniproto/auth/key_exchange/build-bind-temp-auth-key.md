---
title: "miniproto.auth.key_exchange.build_bind_temp_auth_key"
description: "Build Telegram's binding request for a specific outgoing temporary-key message."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.auth.key_exchange.build_bind_temp_auth_key"
source_path: "src/miniproto/auth/key_exchange.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/key_exchange.py#L707"
aliases: ["miniproto.auth.build_bind_temp_auth_key"]
module: "miniproto.auth.key_exchange"
---

## `miniproto.auth.key_exchange.build_bind_temp_auth_key()`

```python
build_bind_temp_auth_key(*, permanent_auth_key: bytes, temporary_auth_key: AuthKeyExchangeResult, session_id: int, msg_id: int) -> functions.AuthBindTempAuthKey
```

Build Telegram's binding request for a specific outgoing temporary-key message.

Reserve the actual session and message IDs before calling this function. Rebuild the request on every retry that receives a different message ID. Only the inner binding proof uses MTProto 1.0, the outer request must use the temporary key with MTProto 2.0.

**Parameters:**

- **permanent_auth_key** (<code>bytes</code>) – Permanent key for this datacenter.
- **temporary_auth_key** (<code>[AuthKeyExchangeResult](/reference/python/miniproto/auth/key_exchange/authkeyexchangeresult/)</code>) – Unexpired key exchange result for the sending session.
- **session_id** (<code>int</code>) – Unsigned MTProto session ID of the outer request.
- **msg_id** (<code>int</code>) – Exact client message ID of the outer request.

**Raises:**

- <code>ValueError</code> – If either key, expiration or message identifier is invalid.
