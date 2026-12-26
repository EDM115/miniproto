# miniproto.session.storage.EncryptedSQLiteSessionStorage.close()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/encryptedsqlitesessionstorage/close/

## `miniproto.session.storage.EncryptedSQLiteSessionStorage.close()`

```python
close() -> None
```

Mark storage closed under the backend lock, after any active locked operation.

Workers that acquire the lock after closure fail, even if queued earlier. `sibling` and `domain_revisions` remain usable.
