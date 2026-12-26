# miniproto.types

Source: https://edm115.github.io/miniproto/reference/python/miniproto/types/

## `miniproto.types`

Frozen public value types produced by client helpers and update conversion.

Freezing prevents attribute reassignment. Raw payloads and metadata may remain mutable.

## Types and constants

- [`PeerKind`](https://edm115.github.io/miniproto/reference/python/miniproto/types/peerkind.md) — Public attribute `miniproto.types.PeerKind`.

## Classes

- [`Peer`](https://edm115.github.io/miniproto/reference/python/miniproto/types/peer.md) — Telegram peer reference suitable for high-level client operations.
- [`User`](https://edm115.github.io/miniproto/reference/python/miniproto/types/user.md) — Normalized Telegram user returned by peer and authorization helpers.
- [`Media`](https://edm115.github.io/miniproto/reference/python/miniproto/types/media.md) — Normalized Telegram media descriptor used for upload and download helpers.
- [`Message`](https://edm115.github.io/miniproto/reference/python/miniproto/types/message.md) — Normalized Telegram message returned by high-level messaging helpers.
- [`Update`](https://edm115.github.io/miniproto/reference/python/miniproto/types/update.md) — Base normalized update with a UTC creation timestamp and optional raw payload.
- [`NewMessage`](https://edm115.github.io/miniproto/reference/python/miniproto/types/newmessage.md) — Update emitted for a newly received message.
