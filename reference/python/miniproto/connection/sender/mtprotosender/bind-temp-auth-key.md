# miniproto.connection.sender.MTProtoSender.bind_temp_auth_key()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/bind-temp-auth-key/

## `miniproto.connection.sender.MTProtoSender.bind_temp_auth_key()`

```python
bind_temp_auth_key(permanent_key: bytes, temporary_key: AuthKeyExchangeResult, request_timeout: float | None = None) -> None
```

Bind this sender's temporary authorization key and require a successful Telegram reply.

Call this before publishing a new temporary sender to callers. A failed binding leaves ordinary requests disabled until a successful binding. The first subsequent API query initializes the connection.

**Parameters:**

- **permanent_key** (<code>bytes</code>) – Permanent key used only to protect the inner binding proof.
- **temporary_key** (<code>[AuthKeyExchangeResult](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/authkeyexchangeresult.md)</code>) – Temporary handshake result matching this sender's encryption key.
- **request_timeout** (<code>float | None</code>) – Optional timeout in seconds for the binding reply.

**Raises:**

- <code>ValueError</code> – The temporary key belongs to a different sender.
- <code>RuntimeError</code> – Another request or binding is already active.
- <code>[ProtocolValidationError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/protocolvalidationerror.md)</code> – Telegram did not confirm the binding.
- <code>[RpcError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror.md)</code> – Telegram rejected the temporary key or binding proof.
