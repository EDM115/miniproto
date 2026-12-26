---
title: "miniproto.connection.sender.MTProtoSender.bind_temp_auth_key"
description: "Bind this sender's temporary authorization key and require a successful Telegram reply."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.connection.sender.MTProtoSender.bind_temp_auth_key"
source_path: "src/miniproto/connection/sender.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/sender.py#L640"
aliases: ["miniproto.connection.MTProtoSender.bind_temp_auth_key"]
module: "miniproto.connection.sender"
---

## `miniproto.connection.sender.MTProtoSender.bind_temp_auth_key()`

```python
bind_temp_auth_key(permanent_key: bytes, temporary_key: AuthKeyExchangeResult, request_timeout: float | None = None) -> None
```

Bind this sender's temporary authorization key and require a successful Telegram reply.

Call this before publishing a new temporary sender to callers. A failed binding leaves ordinary requests disabled until a successful binding. The first subsequent API query initializes the connection.

**Parameters:**

- **permanent_key** (<code>bytes</code>) – Permanent key used only to protect the inner binding proof.
- **temporary_key** (<code>[AuthKeyExchangeResult](/reference/python/miniproto/auth/key_exchange/authkeyexchangeresult/)</code>) – Temporary handshake result matching this sender's encryption key.
- **request_timeout** (<code>float | None</code>) – Optional timeout in seconds for the binding reply.

**Raises:**

- <code>ValueError</code> – The temporary key belongs to a different sender.
- <code>RuntimeError</code> – Another request or binding is already active.
- <code>[ProtocolValidationError](/reference/python/miniproto/errors/protocolvalidationerror/)</code> – Telegram did not confirm the binding.
- <code>[RpcError](/reference/python/miniproto/errors/rpcerror/)</code> – Telegram rejected the temporary key or binding proof.
