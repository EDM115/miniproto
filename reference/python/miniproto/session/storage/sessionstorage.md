# miniproto.session.storage.SessionStorage

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/sessionstorage/

## `miniproto.session.storage.SessionStorage`

Bases: <code>Protocol</code>

Async session persistence contract with atomic synchronous transforms.

## Public members

- [`load()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/sessionstorage/load.md) — Load a detached snapshot or `None` when no session is stored.
- [`save()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/sessionstorage/save.md) — Replace stored state using a detached copy of `data`.
- [`mutate()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/sessionstorage/mutate.md) — Atomically apply a synchronous transform to an isolated current snapshot.
- [`domain_revisions()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/sessionstorage/domain-revisions.md) — Return detached, instance-local change counters per logical domain.
- [`clear()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/sessionstorage/clear.md) — Delete the stored session and advance revisions for removed domains.
- [`close()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/sessionstorage/close.md) — Close this storage instance to later load, save, mutate and clear operations.
