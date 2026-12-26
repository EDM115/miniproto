# miniproto.session.storage.InMemorySessionStorage.mutate()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/inmemorysessionstorage/mutate/

## `miniproto.session.storage.InMemorySessionStorage.mutate()`

```python
mutate(transform: Callable[[Mapping[str, Any] | None], SessionPayload | None]) -> Mapping[str, Any] | None
```

Run a synchronous transform atomically against an isolated snapshot.

Awaitable transforms are rejected so locks are never held across an await.

**Parameters:**

- **transform** (<code>Callable[[Mapping[str, Any] | None], SessionPayload | None]</code>) – Synchronous callback receiving a detached current snapshot and returning replacement state, or `None` to clear it.

**Returns:**

- <code>Mapping[str, Any] | None</code> – A detached committed snapshot or `None` after clearing.

**Raises:**

- <code>TypeError</code> – If the transform returns an awaitable or unsupported payload.
- <code>[SessionStorageError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/sessionstorageerror.md)</code> – If storage is closed.
