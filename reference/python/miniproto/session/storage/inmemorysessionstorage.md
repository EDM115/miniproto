# miniproto.session.storage.InMemorySessionStorage

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/inmemorysessionstorage/

## `miniproto.session.storage.InMemorySessionStorage`

```python
InMemorySessionStorage(initial: SessionPayload | None = None) -> None
```

Thread-safe in-process storage that snapshots all values by serialization.

Initialize optional state and independent per-domain revision counters.

**Parameters:**

- **initial** (<code>SessionPayload | None</code>) – Optional mapping or typed record copied into initial storage state.

## Public members

- [`sibling()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/inmemorysessionstorage/sibling.md) — Return a stable independent named in-memory sibling storage.
- [`load()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/inmemorysessionstorage/load.md) — Return a detached current snapshot while holding the storage lock.
- [`save()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/inmemorysessionstorage/save.md) — Atomically replace state and advance only changed domain revisions.
- [`mutate()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/inmemorysessionstorage/mutate.md) — Run a synchronous transform atomically against an isolated snapshot.
- [`domain_revisions()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/inmemorysessionstorage/domain-revisions.md) — Return a detached revision mapping safe to inspect without locking callers.
- [`clear()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/inmemorysessionstorage/clear.md) — Discard all state and advance revisions for every previously stored domain.
- [`close()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/inmemorysessionstorage/close.md) — Close load, save, mutate and clear; sibling lookup and revisions remain available.
