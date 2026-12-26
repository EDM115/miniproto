# miniproto.media.references

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/references/

## `miniproto.media.references`

Login-local sources for renewing Telegram document and photo references.

Only known media-bearing paths are inspected. The cache keeps bounded source descriptors and reference bytes, never complete messages, user records or session credentials.

## Types and constants

- [`AsyncFileReferenceRefresher`](https://edm115.github.io/miniproto/reference/python/miniproto/media/references/asyncfilereferencerefresher.md) — Public type alias `miniproto.media.references.AsyncFileReferenceRefresher`.
- [`FileReferenceSource`](https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencesource.md) — Public type alias `miniproto.media.references.FileReferenceSource`.

## Classes

- [`FileReferenceCache`](https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencecache.md) — Remember a bounded set of file origins within a single client login.
