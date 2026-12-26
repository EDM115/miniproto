# miniproto.media.cdn.CdnIntegrityError

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/cdnintegrityerror/

## `miniproto.media.cdn.CdnIntegrityError`

Bases: <code>[CdnError](https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/cdnerror.md)</code>

Raised when a CDN range lacks valid `FileHash` coverage or verification fails.

This includes missing hash metadata, non-positive `FileHash.limit`, responses shorter than a declared hash interval, SHA-256 mismatches and intervals exceeding the local one-MiB limit. Each declared limit determines the exact number of decrypted bytes to hash.
