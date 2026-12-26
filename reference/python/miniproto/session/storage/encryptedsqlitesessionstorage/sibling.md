# miniproto.session.storage.EncryptedSQLiteSessionStorage.sibling()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/encryptedsqlitesessionstorage/sibling/

## `miniproto.session.storage.EncryptedSQLiteSessionStorage.sibling()`

```python
sibling(name: str) -> EncryptedSQLiteSessionStorage
```

Create a sibling database with its own salt and encryption key.

**Raises:**

- <code>ValueError</code> – If `name` contains unsafe path characters.

**Parameters:**

- **name** (<code>str</code>) – Portable suffix used to construct the sibling database filename.
