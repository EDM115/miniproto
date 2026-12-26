# miniproto.session.storage.SessionStorage.mutate()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/sessionstorage/mutate/

## `miniproto.session.storage.SessionStorage.mutate()`

```python
mutate(transform: Callable[[Mapping[str, Any] | None], SessionPayload | None]) -> Mapping[str, Any] | None
```

Atomically apply a synchronous transform to an isolated current snapshot.

**Parameters:**

- **transform** (<code>Callable[[Mapping[str, Any] | None], SessionPayload | None]</code>) – Synchronous callback receiving detached stored data and returning replacement data. Returning `None` clears the session.

**Returns:**

- <code>Mapping[str, Any] | None</code> – A detached snapshot of the committed replacement, or `None` after clearing.
