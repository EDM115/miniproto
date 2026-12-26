---
title: "miniproto.client.Client"
description: "Async MTProto client for authorization, raw RPCs, messages, updates and media."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.client.Client"
source_path: "src/miniproto/client.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/client.py#L208"
aliases: ["miniproto.Client"]
module: "miniproto.client"
---

## `miniproto.client.Client`

```python
Client(config: ClientConfig, *, _updates_enabled: bool = True) -> None
```

Async MTProto client for authorization, raw RPCs, messages, updates and media.

`connect` starts local update handling. RPCs create network senders on demand. `disconnect` closes the supplied or default session storage, so use a new client and an open storage instance for a later connection.

Initialize an unconnected client and its session, update and media coordinators.

**Parameters:**

- **config** (<code>[ClientConfig](/reference/python/miniproto/config/clientconfig/)</code>) – Immutable client configuration and session-storage policy.
- **_updates_enabled** (<code>bool</code>) – Internal switch used by auxiliary download clients to avoid starting update handling.

**Raises:**

- <code>ValueError</code> – If default SQLite storage is selected and `MINIPROTO_SESSION_KEY` is absent or contains fewer than 16 encoded bytes.

<details class="security" open markdown="1">
<summary>Security</summary>

If `config.session_storage` is omitted, the client prepares encrypted SQLite storage at `config.session_path`. Protect configuration values, exported session strings and the storage key as credentials.

</details>

## Public members

- [`export_session_string()`](/reference/python/miniproto/client/client/export-session-string/) — Export the current stored session as a portable bearer-secret string.
- [`import_session_string()`](/reference/python/miniproto/client/client/import-session-string/) — Import a portable session into a disconnected client.
- [`connect()`](/reference/python/miniproto/client/client/connect/) — Mark the client connected and start update handling when enabled.
- [`disconnect()`](/reference/python/miniproto/client/client/disconnect/) — Stop updates, senders, schedulers, auxiliary clients and session storage.
- [`is_authorized()`](/reference/python/miniproto/client/client/is-authorized/) — Return whether the stored key has a known account login.
- [`log_out()`](/reference/python/miniproto/client/client/log-out/) — End this Telegram authorization and discard login-scoped state, retaining future authentication tokens.
- [`begin_phone_login()`](/reference/python/miniproto/client/client/begin-phone-login/) — Start a step-by-step login for an interactive UI or a command-line prompt.
- [`sign_in_qr()`](/reference/python/miniproto/client/client/sign-in-qr/) — Show rotating login tokens until a signed-in device approves this client.
- [`sign_in_phone()`](/reference/python/miniproto/client/client/sign-in-phone/) — Authorize a user account with a phone code and optional two-step password callback.
- [`sign_in_bot()`](/reference/python/miniproto/client/client/sign-in-bot/) — Authorize the client as a bot and synchronize updates when enabled.
- [`get_me()`](/reference/python/miniproto/client/client/get-me/) — Return the authorized user, optionally bypassing the peer cache.
- [`resolve_peer()`](/reference/python/miniproto/client/client/resolve-peer/) — Resolve a peer object, numeric ID, username, self alias or cached phone number.
- [`resolve_peer_photo_location()`](/reference/python/miniproto/client/client/resolve-peer-photo-location/) — Resolve a profile photo using the strongest permitted peer reference.
- [`send_message()`](/reference/python/miniproto/client/client/send-message/) — Send text to a resolved peer and return the resulting normalized message.
- [`get_history()`](/reference/python/miniproto/client/client/get-history/) — Fetch normalized message history for a peer using Telegram pagination fields.
- [`iter_history()`](/reference/python/miniproto/client/client/iter-history/) — Yield concrete messages from newest to oldest, fetching a page only when the caller needs it.
- [`edit_message()`](/reference/python/miniproto/client/client/edit-message/) — Edit a message's text and optional media settings, returning the updated message.
- [`delete_messages()`](/reference/python/miniproto/client/client/delete-messages/) — Delete one or more messages and return Telegram's raw affected-history result.
- [`send_file()`](/reference/python/miniproto/client/client/send-file/) — Upload or reuse media, send it to `peer` and return the resulting message.
- [`download_media()`](/reference/python/miniproto/client/client/download-media/) — Download media to memory, a path or a writable destination.
- [`iter_download()`](/reference/python/miniproto/client/client/iter-download/) — Stream ordered media bytes without materializing the complete download.
- [`file_reference_refresher()`](/reference/python/miniproto/client/client/file-reference-refresher/) — Create a one-use lookup for a specific file source that the automatic cache omits.
- [`get_business_connection()`](/reference/python/miniproto/client/client/get-business-connection/) — Return a bot's current business connection, including rights, disabled state and target DC.
- [`invoke()`](/reference/python/miniproto/client/client/invoke/) — Invoke a low-level Telegram request on the appropriate datacenter.
- [`wait_for_updates()`](/reference/python/miniproto/client/client/wait-for-updates/) — Wait for the current update-processing task to stop or fail
- [`iter_updates()`](/reference/python/miniproto/client/client/iter-updates/) — Yield updates accepted by the update manager's public FIFO queue.
- [`on()`](/reference/python/miniproto/client/client/on/) — Register an update handler directly or return a decorator for that handler type.
- [`refresh_dc_options()`](/reference/python/miniproto/client/client/refresh-dc-options/) — Fetch current Telegram data center routes and atomically persist them without changing accounts.
