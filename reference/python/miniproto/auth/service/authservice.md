# miniproto.auth.service.AuthService

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice/

## `miniproto.auth.service.AuthService`

```python
AuthService(config: ClientConfig, storage: SessionStorage, invoker: RawInvoker) -> None
```

Run sign-in and data-center authorization flows for one client session.

**Parameters:**

- **config** (<code>[ClientConfig](https://edm115.github.io/miniproto/reference/python/miniproto/config/clientconfig.md)</code>) – Client credentials and default data-center configuration.
- **storage** (<code>[SessionStorage](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/sessionstorage.md)</code>) – Session storage receiving successful authorization state.
- **invoker** (<code>[RawInvoker](https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/rawinvoker.md)</code>) – Callable that sends raw Telegram requests, synchronously or asynchronously.

Bind the client configuration, session storage and raw-request invoker.

**Parameters:**

- **config** (<code>[ClientConfig](https://edm115.github.io/miniproto/reference/python/miniproto/config/clientconfig.md)</code>) – Client credentials and default data-center configuration.
- **storage** (<code>[SessionStorage](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/sessionstorage.md)</code>) – Mutable session storage for authorization state.
- **invoker** (<code>[RawInvoker](https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/rawinvoker.md)</code>) – Callable that returns or awaits raw Telegram RPC results.

## Public members

- [`sign_in_phone()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice/sign-in-phone.md) — Sign in a phone-number account, requesting a code and optional 2FA password.
- [`begin_phone_login()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice/begin-phone-login.md) — Begin a login with saved future tokens, letting Telegram choose the next challenge.
- [`sign_in_bot()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice/sign-in-bot.md) — Authorize a bot token and persist the authenticated bot identity.
- [`export_authorization()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice/export-authorization.md) — Export the current user authorization for import at another data center.
- [`import_authorization()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice/import-authorization.md) — Import an exported authorization and persist it when it includes user data.
- [`persist_dc_options()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice/persist-dc-options.md) — Normalize DC options from `help.getConfig` and atomically store them in the session.
- [`select_current_dc()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice/select-current-dc.md) — Select an endpoint for the persisted DC, preferring non-media candidates.
- [`handle_dc_migration()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice/handle-dc-migration.md) — Prepare Telegram's requested DC migration without changing the active session.
