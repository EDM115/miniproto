# miniproto.media.cdn.get_cdn_file_part()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/get-cdn-file-part/

## `miniproto.media.cdn.get_cdn_file_part()`

```python
get_cdn_file_part(origin_invoke: RawInvoker, cdn_invoke: RawInvoker, redirect: CdnRedirect, *, offset: int, limit: int, request_timeout: float | None = None, confirm_eof: bool = False, target_end: int | None = None) -> bytes
```

Fetch, decrypt and hash-verify one CDN file range.

**Parameters:**

- **origin_invoke** (<code>RawInvoker</code>) – Async master-DC invoker used for hashes and reupload authorization.
- **cdn_invoke** (<code>RawInvoker</code>) – Async CDN-DC invoker used only for `upload.getCdnFile`.
- **redirect** (<code>[CdnRedirect](https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/cdnredirect.md)</code>) – CDN credentials and encryption metadata returned by Telegram.
- **offset** (<code>int</code>) – Byte offset of the requested range and CTR stream.
- **limit** (<code>int</code>) – Maximum plaintext bytes to return, up to one MiB. Retrieval covers complete hash intervals and can overfetch aligned ciphertext ranges.
- **request_timeout** (<code>float | None</code>) – Optional per-RPC timeout in seconds.
- **confirm_eof** (<code>bool</code>) – Require an empty aligned CDN reply after the final origin hash for an unknown-size stream.
- **target_end** (<code>int | None</code>) – Exclusive end of a finite transfer. A short reply before this point must have further authenticated coverage. Continuing transfers can retain the verified remainder of one hash interval for adjacent parts.

**Returns:**

- <code>bytes</code> – The requested slice of complete SHA-256-verified plaintext intervals, at most `limit` bytes.

**Raises:**

- <code>ValueError</code> – The requested bounds are invalid, or redirect key/IV lengths or the CTR offset violate decryption constraints.
- <code>[CdnIntegrityError](https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/cdnintegrityerror.md)</code> – The range lacks complete valid hash coverage, its digest mismatches or a hash interval exceeds one MiB.
- <code>[CdnError](https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/cdnerror.md)</code> – Telegram returns an unsupported CDN response.
- <code>CancelledError</code> – The caller cancels the awaited transfer.
