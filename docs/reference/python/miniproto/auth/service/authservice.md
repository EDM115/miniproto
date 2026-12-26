---
title: "miniproto.auth.service.AuthService"
description: "Run sign-in and data-center authorization flows for one client session."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.auth.service.AuthService"
source_path: "src/miniproto/auth/service.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/service.py#L41"
aliases: ["miniproto.AuthService","miniproto.auth.AuthService"]
module: "miniproto.auth.service"
---

## `miniproto.auth.service.AuthService`

```python
AuthService(config: ClientConfig, storage: SessionStorage, invoker: RawInvoker) -> None
```

Run sign-in and data-center authorization flows for one client session.

**Parameters:**

- **config** (<code>[ClientConfig](/reference/python/miniproto/config/clientconfig/)</code>) – Client credentials and default data-center configuration.
- **storage** (<code>[SessionStorage](/reference/python/miniproto/session/storage/sessionstorage/)</code>) – Session storage receiving successful authorization state.
- **invoker** (<code>[RawInvoker](/reference/python/miniproto/auth/service/rawinvoker/)</code>) – Callable that sends raw Telegram requests, synchronously or asynchronously.

Bind the client configuration, session storage and raw-request invoker.

**Parameters:**

- **config** (<code>[ClientConfig](/reference/python/miniproto/config/clientconfig/)</code>) – Client credentials and default data-center configuration.
- **storage** (<code>[SessionStorage](/reference/python/miniproto/session/storage/sessionstorage/)</code>) – Mutable session storage for authorization state.
- **invoker** (<code>[RawInvoker](/reference/python/miniproto/auth/service/rawinvoker/)</code>) – Callable that returns or awaits raw Telegram RPC results.

## Public members

- [`sign_in_phone()`](/reference/python/miniproto/auth/service/authservice/sign-in-phone/) — Sign in a phone-number account, requesting a code and optional 2FA password.
- [`begin_phone_login()`](/reference/python/miniproto/auth/service/authservice/begin-phone-login/) — Begin a login with saved future tokens, letting Telegram choose the next challenge.
- [`sign_in_bot()`](/reference/python/miniproto/auth/service/authservice/sign-in-bot/) — Authorize a bot token and persist the authenticated bot identity.
- [`export_authorization()`](/reference/python/miniproto/auth/service/authservice/export-authorization/) — Export the current user authorization for import at another data center.
- [`import_authorization()`](/reference/python/miniproto/auth/service/authservice/import-authorization/) — Import an exported authorization and persist it when it includes user data.
- [`persist_dc_options()`](/reference/python/miniproto/auth/service/authservice/persist-dc-options/) — Normalize DC options from `help.getConfig` and atomically store them in the session.
- [`select_current_dc()`](/reference/python/miniproto/auth/service/authservice/select-current-dc/) — Select an endpoint for the persisted DC, preferring non-media candidates.
- [`handle_dc_migration()`](/reference/python/miniproto/auth/service/authservice/handle-dc-migration/) — Prepare Telegram's requested DC migration without changing the active session.
