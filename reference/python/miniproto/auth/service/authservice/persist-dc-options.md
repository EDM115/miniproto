# miniproto.auth.service.AuthService.persist_dc_options()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice/persist-dc-options/

## `miniproto.auth.service.AuthService.persist_dc_options()`

```python
persist_dc_options(raw_config: object) -> tuple[DCOption, ...]
```

Normalize DC options from `help.getConfig` and atomically store them in the session.

**Parameters:**

- **raw_config** (<code>object</code>) – Telegram configuration result exposing `dc_options` and optional `this_dc`.

**Returns:**

- <code>tuple[[DCOption](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/dcoption.md), ...]</code> – The normalized, persisted data-center options.
