# miniproto.auth.bootstrap.ensure_auth_key()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/bootstrap/ensure-auth-key/

## `miniproto.auth.bootstrap.ensure_auth_key()`

```python
ensure_auth_key(config: ClientConfig, storage: SessionStorage) -> None
```

Preserve an existing MTProto key or create and store one with DC options.

An existing key is retained without contacting Telegram to check its validity. When no key is present, perform the unencrypted authorization-key exchange, then atomically store its key, salt, server-time offset and selected data-center options.

**Parameters:**

- **config** (<code>[ClientConfig](https://edm115.github.io/miniproto/reference/python/miniproto/config/clientconfig.md)</code>) – Client configuration, including target DC and test-mode selection.
- **storage** (<code>[SessionStorage](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/sessionstorage.md)</code>) – Mutable session store to inspect and update.

**Raises:**

- <code>ValueError</code> – If the configured DC or Telegram key-exchange response is invalid.
- <code>ConnectionError</code> – If the unencrypted exchange receives an unexpected quick ACK.
