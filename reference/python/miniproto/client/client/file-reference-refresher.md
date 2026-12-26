# miniproto.client.Client.file_reference_refresher()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/file-reference-refresher/

## `miniproto.client.Client.file_reference_refresher()`

```python
file_reference_refresher(source: FileReferenceSource) -> AsyncFileReferenceRefresher
```

Create a one-use lookup for a specific file source that the automatic cache omits.

Pass the callback as `file_reference_refresher` to `download_media` or `iter_download` on this client. Creating the callback makes no request. A rejected reference can trigger a targeted Telegram read, without purchasing media, fetching a URL directly or adding the source to the automatic cache. Discard unused callbacks when the operation ends.

**Parameters:**

- **source** (<code>[FileReferenceSource](https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencesource.md)</code>) – An observed WebPage, a message with already revealed paid media, or a request for a single admin-log event or Stars transaction belonging to this login.

**Returns:**

- <code>[AsyncFileReferenceRefresher](https://edm115.github.io/miniproto/reference/python/miniproto/media/references/asyncfilereferencerefresher.md)</code> – Async callback bound to the client's current login, for a single download.
