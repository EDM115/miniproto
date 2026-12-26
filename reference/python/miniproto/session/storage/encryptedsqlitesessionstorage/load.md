# miniproto.session.storage.EncryptedSQLiteSessionStorage.load()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/encryptedsqlitesessionstorage/load/

## `miniproto.session.storage.EncryptedSQLiteSessionStorage.load()`

```python
load() -> Mapping[str, Any] | None
```

Load and authenticate a detached session snapshot on a worker thread.

**Raises:**

- <code>[SessionEnvelopeError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/sessionenvelopeerror.md)</code> – If encrypted content cannot be authenticated or decoded.
- <code>[SessionStorageError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/sessionstorageerror.md)</code> – If SQLite loading fails or storage is closed.
