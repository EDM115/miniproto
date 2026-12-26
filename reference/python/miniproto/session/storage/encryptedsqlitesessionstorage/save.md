# miniproto.session.storage.EncryptedSQLiteSessionStorage.save()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/encryptedsqlitesessionstorage/save/

## `miniproto.session.storage.EncryptedSQLiteSessionStorage.save()`

```python
save(data: SessionPayload) -> None
```

Atomically replace changed encrypted domains on a worker thread.

**Parameters:**

- **data** (<code>SessionPayload</code>) – Session mapping or typed record to serialize and protect.
