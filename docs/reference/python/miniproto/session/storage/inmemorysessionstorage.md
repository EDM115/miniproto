---
title: "miniproto.session.storage.InMemorySessionStorage"
description: "Thread-safe in-process storage that snapshots all values by serialization."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.session.storage.InMemorySessionStorage"
source_path: "src/miniproto/session/storage.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/session/storage.py#L150"
aliases: ["miniproto.InMemorySessionStorage","miniproto.session.InMemorySessionStorage"]
module: "miniproto.session.storage"
---

## `miniproto.session.storage.InMemorySessionStorage`

```python
InMemorySessionStorage(initial: SessionPayload | None = None) -> None
```

Thread-safe in-process storage that snapshots all values by serialization.

Initialize optional state and independent per-domain revision counters.

**Parameters:**

- **initial** (<code>SessionPayload | None</code>) – Optional mapping or typed record copied into initial storage state.

## Public members

- [`sibling()`](/reference/python/miniproto/session/storage/inmemorysessionstorage/sibling/) — Return a stable independent named in-memory sibling storage.
- [`load()`](/reference/python/miniproto/session/storage/inmemorysessionstorage/load/) — Return a detached current snapshot while holding the storage lock.
- [`save()`](/reference/python/miniproto/session/storage/inmemorysessionstorage/save/) — Atomically replace state and advance only changed domain revisions.
- [`mutate()`](/reference/python/miniproto/session/storage/inmemorysessionstorage/mutate/) — Run a synchronous transform atomically against an isolated snapshot.
- [`domain_revisions()`](/reference/python/miniproto/session/storage/inmemorysessionstorage/domain-revisions/) — Return a detached revision mapping safe to inspect without locking callers.
- [`clear()`](/reference/python/miniproto/session/storage/inmemorysessionstorage/clear/) — Discard all state and advance revisions for every previously stored domain.
- [`close()`](/reference/python/miniproto/session/storage/inmemorysessionstorage/close/) — Close load, save, mutate and clear; sibling lookup and revisions remain available.
