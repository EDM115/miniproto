# miniproto.session.strings

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/

## `miniproto.session.strings`

Import and export validated portable bearer session strings without client dependencies.

Only protected native strings use scrypt-derived AES-256-GCM authenticated encryption.
Plain native strings, Telethon strings and Pyrogram strings are bearer encodings:
they are validated for shape and may carry a checksum, but do not authenticate a
holder or protect their contained authorization key.

## Types and constants

- [`SessionStringFormat`](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/sessionstringformat.md) — Public attribute `miniproto.session.strings.SessionStringFormat`.
- [`NATIVE_SESSION_PREFIX`](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/native-session-prefix.md) — Public attribute `miniproto.session.strings.NATIVE_SESSION_PREFIX`.
- [`MAX_SESSION_PAYLOAD_BYTES`](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/max-session-payload-bytes.md) — Public attribute `miniproto.session.strings.MAX_SESSION_PAYLOAD_BYTES`.
- [`MAX_SESSION_STRING_CHARS`](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/max-session-string-chars.md) — Public attribute `miniproto.session.strings.MAX_SESSION_STRING_CHARS`.
- [`MAX_DC_OPTIONS`](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/max-dc-options.md) — Public attribute `miniproto.session.strings.MAX_DC_OPTIONS`.
- [`MAX_PEERS`](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/max-peers.md) — Public attribute `miniproto.session.strings.MAX_PEERS`.

## Classes

- [`SessionString`](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/sessionstring.md) — Session contents with a redacted `repr`.

## Functions

- [`export_session_string()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/export-session-string.md) — Export a typed or decoded session record in a portable bearer format.
- [`import_session_string()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/import-session-string.md) — Import a native, Telethon v1 or Pyrogram string into a validated record.
