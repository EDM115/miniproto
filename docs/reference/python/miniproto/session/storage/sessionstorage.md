---
title: "miniproto.session.storage.SessionStorage"
description: "Async session persistence contract with atomic synchronous transforms."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.session.storage.SessionStorage"
source_path: "src/miniproto/session/storage.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/session/storage.py#L102"
aliases: ["miniproto.SessionStorage","miniproto.session.SessionStorage"]
module: "miniproto.session.storage"
---

## `miniproto.session.storage.SessionStorage`

Bases: <code>Protocol</code>

Async session persistence contract with atomic synchronous transforms.

## Public members

- [`load()`](/reference/python/miniproto/session/storage/sessionstorage/load/) — Load a detached snapshot or `None` when no session is stored.
- [`save()`](/reference/python/miniproto/session/storage/sessionstorage/save/) — Replace stored state using a detached copy of `data`.
- [`mutate()`](/reference/python/miniproto/session/storage/sessionstorage/mutate/) — Atomically apply a synchronous transform to an isolated current snapshot.
- [`domain_revisions()`](/reference/python/miniproto/session/storage/sessionstorage/domain-revisions/) — Return detached, instance-local change counters per logical domain.
- [`clear()`](/reference/python/miniproto/session/storage/sessionstorage/clear/) — Delete the stored session and advance revisions for removed domains.
- [`close()`](/reference/python/miniproto/session/storage/sessionstorage/close/) — Close this storage instance to later load, save, mutate and clear operations.
