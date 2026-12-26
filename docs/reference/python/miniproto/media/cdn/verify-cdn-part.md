---
title: "miniproto.media.cdn.verify_cdn_part"
description: "Verify a decrypted CDN chunk against complete declared SHA-256 hash intervals."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.media.cdn.verify_cdn_part"
source_path: "src/miniproto/media/cdn.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/cdn.py#L332"
module: "miniproto.media.cdn"
---

## `miniproto.media.cdn.verify_cdn_part()`

```python
verify_cdn_part(invoke: RawInvoker, redirect: CdnRedirect, *, offset: int, data: bytes, known_hashes: dict[int, types.FileHash] | None = None, request_timeout: float | None = None) -> None
```

Verify a decrypted CDN chunk against complete declared SHA-256 hash intervals.

**Parameters:**

- **invoke** (<code>RawInvoker</code>) – Async raw-RPC invoker used to request missing CDN hash metadata.
- **redirect** (<code>[CdnRedirect](/reference/python/miniproto/media/cdn/cdnredirect/)</code>) – CDN token and redirect-provided hash metadata for this file.
- **offset** (<code>int</code>) – File offset of the first byte in `data`.
- **data** (<code>bytes</code>) – Decrypted bytes beginning at a hash interval's exact offset, bytes are not zeroized.
- **known_hashes** (<code>dict[int, FileHash] | None</code>) – Optional mutable cache of origin hashes for this file. Conflicts with the redirect's transfer-scoped index are rejected.
- **request_timeout** (<code>float | None</code>) – Optional per-RPC timeout in seconds for missing hash fetches.

**Raises:**

- <code>[CdnIntegrityError](/reference/python/miniproto/media/cdn/cdnintegrityerror/)</code> – The range exceeds the CTR address space, any byte lacks a complete declared hash interval, hash metadata is invalid or a SHA-256 digest mismatches.
- <code>CancelledError</code> – The awaited metadata request is cancelled.

Missing metadata is fetched from the master DC with `upload.getCdnFileHashes`. `data` must contain complete consecutive hash intervals, each starting at the declared `FileHash.offset` and containing exactly `FileHash.limit` bytes. This helper does not retrieve missing plaintext for partial intervals.
