# miniproto.media.download.MediaIntegrityError

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/download/mediaintegrityerror/

## `miniproto.media.download.MediaIntegrityError`

```python
MediaIntegrityError(reason: str, *, offset: int, limit: int) -> None
```

Bases: <code>[MediaDownloadError](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/mediadownloaderror.md)</code>

Raised when declared file hashes or download-range invariants are violated.

**Parameters:**

- **reason** (<code>str</code>) – Machine-readable explanation of the integrity failure.
- **offset** (<code>int</code>) – First affected media byte offset.
- **limit** (<code>int</code>) – Number of affected bytes.

Record the corrupted interval and format the transfer error message.

**Parameters:**

- **reason** (<code>str</code>) – Integrity-failure classification included in the exception message.
- **offset** (<code>int</code>) – First affected byte offset.
- **limit** (<code>int</code>) – Number of affected bytes.
