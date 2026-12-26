---
title: "miniproto.session.storage.EncryptedSQLiteSessionStorage"
description: "Thread-safe SQLite persistence with per-domain authenticated encryption."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.session.storage.EncryptedSQLiteSessionStorage"
source_path: "src/miniproto/session/storage.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/session/storage.py#L334"
aliases: ["miniproto.EncryptedSQLiteSessionStorage","miniproto.session.EncryptedSQLiteSessionStorage"]
module: "miniproto.session.storage"
---

## `miniproto.session.storage.EncryptedSQLiteSessionStorage`

```python
EncryptedSQLiteSessionStorage(path: str | os.PathLike[str], key: bytes | str | None = None) -> None
```

Thread-safe SQLite persistence with per-domain authenticated encryption.

AES-256-GCM authenticates each domain with a key derived from the database salt and supplied key material. Reads and writes run on worker threads. SQLite `BEGIN IMMEDIATE` serializes mutations. Legacy single-record payloads migrate to separate encrypted domains on the next replacement or mutation.

Cancelling a direct async call can leave its worker running and a write may still commit. The client storage wrapper waits for backend completion and reconciles its cache before propagating cancellation.

Open a lazy encrypted database using explicit or environment key material.

**Parameters:**

- **path** (<code>str | PathLike[str]</code>) – SQLite database path created lazily on first write.
- **key** (<code>bytes | str | None</code>) – Secret bytes/text or `None` to read `MINIPROTO_SESSION_KEY`.

**Raises:**

- <code>ValueError</code> – If no key is supplied or its material is under 16 bytes.

## Public members

- [`sibling()`](/reference/python/miniproto/session/storage/encryptedsqlitesessionstorage/sibling/) — Create a sibling database with its own salt and encryption key.
- [`load()`](/reference/python/miniproto/session/storage/encryptedsqlitesessionstorage/load/) — Load and authenticate a detached session snapshot on a worker thread.
- [`save()`](/reference/python/miniproto/session/storage/encryptedsqlitesessionstorage/save/) — Atomically replace changed encrypted domains on a worker thread.
- [`mutate()`](/reference/python/miniproto/session/storage/encryptedsqlitesessionstorage/mutate/) — Atomically transform detached state under SQLite's write transaction.
- [`domain_revisions()`](/reference/python/miniproto/session/storage/encryptedsqlitesessionstorage/domain-revisions/) — Return local copy-safe revisions advanced after successful writes.
- [`clear()`](/reference/python/miniproto/session/storage/encryptedsqlitesessionstorage/clear/) — Delete both legacy and domain rows transactionally on a worker thread.
- [`close()`](/reference/python/miniproto/session/storage/encryptedsqlitesessionstorage/close/) — Mark storage closed under the backend lock, after any active locked operation.
