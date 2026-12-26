# miniproto.media.cdn.cdn_redirect_from_raw()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/cdn-redirect-from-raw/

## `miniproto.media.cdn.cdn_redirect_from_raw()`

```python
cdn_redirect_from_raw(result: object) -> CdnRedirect | None
```

Convert a raw CDN redirect response to stable transfer metadata.

**Parameters:**

- **result** (<code>object</code>) – Raw result returned by `upload.getFile`.

**Returns:**

- **A** (<code>[CdnRedirect](https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/cdnredirect.md) | None</code>) – class:`CdnRedirect` for a CDN redirect, otherwise `None`.
