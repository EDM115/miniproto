# miniproto.media.cdn

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/

## `miniproto.media.cdn`

Telegram CDN retrieval, AES-CTR decryption and `FileHash`-bounded integrity checks.

The module accepts and returns immutable `bytes`. It does not zeroize ciphertext, plaintext, redirect keys, IVs or temporary counter buffers. Callers that require memory sanitization must manage process and buffer lifetimes.

## Types and constants

- [`CDN_HASH_BLOCK_SIZE`](https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/cdn-hash-block-size.md) — Public attribute `miniproto.media.cdn.CDN_HASH_BLOCK_SIZE`.

## Classes

- [`CdnError`](https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/cdnerror.md) — Base exception for unsupported CDN responses and integrity failures.
- [`CdnIntegrityError`](https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/cdnintegrityerror.md) — Raised when a CDN range lacks valid `FileHash` coverage or verification fails.
- [`CdnRedirect`](https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/cdnredirect.md) — Metadata supplied by Telegram when it redirects a file to its CDN.

## Functions

- [`get_cdn_file_part()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/get-cdn-file-part.md) — Fetch, decrypt and hash-verify one CDN file range.
- [`verify_cdn_part()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/verify-cdn-part.md) — Verify a decrypted CDN chunk against complete declared SHA-256 hash intervals.
- [`cdn_redirect_from_raw()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/cdn-redirect-from-raw.md) — Convert a raw CDN redirect response to stable transfer metadata.
- [`decrypt_cdn_chunk()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/decrypt-cdn-chunk.md) — Decrypt a CDN ciphertext range with the counter aligned to its file offset.
