# miniproto.client.Client

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/

## `miniproto.client.Client`

```python
Client(config: ClientConfig, *, _updates_enabled: bool = True) -> None
```

Async MTProto client for authorization, raw RPCs, messages, updates and media.

`connect` starts local update handling. RPCs create network senders on demand. `disconnect` closes the supplied or default session storage, so use a new client and an open storage instance for a later connection.

Initialize an unconnected client and its session, update and media coordinators.

**Parameters:**

- **config** (<code>[ClientConfig](https://edm115.github.io/miniproto/reference/python/miniproto/config/clientconfig.md)</code>) – Immutable client configuration and session-storage policy.
- **_updates_enabled** (<code>bool</code>) – Internal switch used by auxiliary download clients to avoid starting update handling.

**Raises:**

- <code>ValueError</code> – If default SQLite storage is selected and `MINIPROTO_SESSION_KEY` is absent or contains fewer than 16 encoded bytes.

<details class="security" open markdown="1">
<summary>Security</summary>

If `config.session_storage` is omitted, the client prepares encrypted SQLite storage at `config.session_path`. Protect configuration values, exported session strings and the storage key as credentials.

</details>

## Public members

- [`export_session_string()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/export-session-string.md) — Export the current stored session as a portable bearer-secret string.
- [`import_session_string()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/import-session-string.md) — Import a portable session into a disconnected client.
- [`connect()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/connect.md) — Mark the client connected and start update handling when enabled.
- [`disconnect()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/disconnect.md) — Stop updates, senders, schedulers, auxiliary clients and session storage.
- [`is_authorized()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/is-authorized.md) — Return whether the stored key has a known account login.
- [`log_out()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/log-out.md) — End this Telegram authorization and discard login-scoped state, retaining future authentication tokens.
- [`begin_phone_login()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/begin-phone-login.md) — Start a step-by-step login for an interactive UI or a command-line prompt.
- [`sign_in_qr()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/sign-in-qr.md) — Show rotating login tokens until a signed-in device approves this client.
- [`sign_in_phone()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/sign-in-phone.md) — Authorize a user account with a phone code and optional two-step password callback.
- [`sign_in_bot()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/sign-in-bot.md) — Authorize the client as a bot and synchronize updates when enabled.
- [`get_me()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/get-me.md) — Return the authorized user, optionally bypassing the peer cache.
- [`resolve_peer()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/resolve-peer.md) — Resolve a peer object, numeric ID, username, self alias or cached phone number.
- [`resolve_peer_photo_location()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/resolve-peer-photo-location.md) — Resolve a profile photo using the strongest permitted peer reference.
- [`send_message()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/send-message.md) — Send text to a resolved peer and return the resulting normalized message.
- [`get_history()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/get-history.md) — Fetch normalized message history for a peer using Telegram pagination fields.
- [`iter_history()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/iter-history.md) — Yield concrete messages from newest to oldest, fetching a page only when the caller needs it.
- [`edit_message()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/edit-message.md) — Edit a message's text and optional media settings, returning the updated message.
- [`delete_messages()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/delete-messages.md) — Delete one or more messages and return Telegram's raw affected-history result.
- [`send_file()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/send-file.md) — Upload or reuse media, send it to `peer` and return the resulting message.
- [`download_media()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/download-media.md) — Download media to memory, a path or a writable destination.
- [`iter_download()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/iter-download.md) — Stream ordered media bytes without materializing the complete download.
- [`file_reference_refresher()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/file-reference-refresher.md) — Create a one-use lookup for a specific file source that the automatic cache omits.
- [`get_business_connection()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/get-business-connection.md) — Return a bot's current business connection, including rights, disabled state and target DC.
- [`invoke()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/invoke.md) — Invoke a low-level Telegram request on the appropriate datacenter.
- [`wait_for_updates()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/wait-for-updates.md) — Wait for the current update-processing task to stop or fail
- [`iter_updates()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/iter-updates.md) — Yield updates accepted by the update manager's public FIFO queue.
- [`on()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/on.md) — Register an update handler directly or return a decorator for that handler type.
- [`refresh_dc_options()`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/refresh-dc-options.md) — Fetch current Telegram data center routes and atomically persist them without changing accounts.
