# miniproto.session

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/

## `miniproto.session`

Public session models, storage backends and portable string codecs.

## Classes

- [`AuthKey`](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/authkey.md) — Validated non-empty MTProto authorization key bound to a positive DC.
- [`DCOption`](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/dcoption.md) — One validated Telegram data-centre endpoint and optional transport secret.
- [`PeerCacheEntry`](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/peercacheentry.md) — Durable peer lookup metadata with a shallow-copied optional raw-field mapping.
- [`SessionRecord`](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/sessionrecord.md) — Complete versioned session state with frozen, shallow collection snapshots.
- [`UpdateState`](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/updatestate.md) — Non-negative Telegram update cursors and their associated server timestamp.
- [`UserIdentity`](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/useridentity.md) — Durable Telegram user identity with optional private contact metadata.
- [`EncryptedSQLiteSessionStorage`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/encryptedsqlitesessionstorage.md) — Thread-safe SQLite persistence with per-domain authenticated encryption.
- [`InMemorySessionStorage`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/inmemorysessionstorage.md) — Thread-safe in-process storage that snapshots all values by serialization.
- [`SessionStorage`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/sessionstorage.md) — Async session persistence contract with atomic synchronous transforms.
- [`SessionString`](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/sessionstring.md) — Session contents with a redacted `repr`.

## Functions

- [`session_record_from_mapping()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/session-record-from-mapping.md) — Construct a validated record from a decoded canonical mapping.
- [`session_record_to_mapping()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/session-record-to-mapping.md) — Serialize a typed record to the canonical storage-compatible mapping.
- [`export_session_string()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/export-session-string.md) — Export a typed or decoded session record in a portable bearer format.
- [`import_session_string()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/import-session-string.md) — Import a native, Telethon v1 or Pyrogram string into a validated record.

## Types and constants

- [`SessionStringFormat`](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/sessionstringformat.md) — Public attribute `miniproto.session.strings.SessionStringFormat`.
