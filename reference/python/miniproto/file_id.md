# miniproto.file_id

Source: https://edm115.github.io/miniproto/reference/python/miniproto/file_id/

## `miniproto.file_id`

Local `mpf1_` identifiers that serialize Telegram media references.

The base64 JSON payload contains access hashes and file references without encryption. Reuse still depends on Telegram accepting those references and the current account's access.

## Types and constants

- [`FILE_ID_PREFIX`](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/file-id-prefix.md) — Public attribute `miniproto.file_id.FILE_ID_PREFIX`.

## Classes

- [`DecodedFileId`](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/decodedfileid.md) — Decoded local file-id fields used to recreate a media location or input media.

## Functions

- [`is_file_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/is-file-id.md) — Return whether a value has the miniproto file-id prefix.
- [`encode_file_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/encode-file-id.md) — Encode supported Telegram media or input locations into a local file ID.
- [`try_encode_file_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/try-encode-file-id.md) — Best-effort variant of :func:`encode_file_id`.
- [`decode_file_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/decode-file-id.md) — Decode an `mpf1_` file ID without contacting Telegram.
- [`media_from_file_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/media-from-file-id.md) — Decode a local file ID into a reusable `Media` value.
- [`input_media_from_file_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/input-media-from-file-id.md) — Decode a file ID into Telegram input media.
