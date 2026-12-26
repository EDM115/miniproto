# miniproto.media.references.FileReferenceCache.explicit_refresher()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencecache/explicit-refresher/

## `miniproto.media.references.FileReferenceCache.explicit_refresher()`

```python
explicit_refresher(source: FileReferenceSource, invoke: _Invoke, resolve: _Resolve) -> AsyncFileReferenceRefresher
```

Prepare a single explicit Telegram lookup without registering a reusable file origin.

**Parameters:**

- **source** (<code>[FileReferenceSource](https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencesource.md)</code>) – A raw webpage, revealed paid message, single admin event getter or single transaction getter.
- **invoke** (<code>_Invoke</code>) – Current client's Telegram read path.
- **resolve** (<code>_Resolve</code>) – Current client's peer resolver for an already revealed paid message.
