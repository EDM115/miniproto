# miniproto.session.storage.EncryptedSQLiteSessionStorage.mutate()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/encryptedsqlitesessionstorage/mutate/

## `miniproto.session.storage.EncryptedSQLiteSessionStorage.mutate()`

```python
mutate(transform: Callable[[Mapping[str, Any] | None], SessionPayload | None]) -> Mapping[str, Any] | None
```

Atomically transform detached state under SQLite's write transaction.

The synchronous transform runs on a worker thread while the backend lock and `BEGIN IMMEDIATE` transaction prevent competing writes from losing updates.

**Parameters:**

- **transform** (<code>Callable[[Mapping[str, Any] | None], SessionPayload | None]</code>) – Synchronous callback receiving a detached current snapshot and returning replacement state, or `None` to clear it.

**Returns:**

- <code>Mapping[str, Any] | None</code> – A detached committed snapshot or `None` after clearing.

**Raises:**

- <code>TypeError</code> – If the transform returns an awaitable or unsupported payload.
- <code>[SessionStorageError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/sessionstorageerror.md)</code> – If storage is closed or a SQLite operation fails.
