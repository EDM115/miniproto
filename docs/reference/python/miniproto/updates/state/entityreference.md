---
title: "miniproto.updates.state.EntityReference"
description: "Persistent, normalized peer data learned while processing updates."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.updates.state.EntityReference"
source_path: "src/miniproto/updates/state.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/updates/state.py#L49"
aliases: ["miniproto.updates.EntityReference"]
module: "miniproto.updates.state"
---

## `miniproto.updates.state.EntityReference`

```python
EntityReference(id: int, kind: PeerKind, access_hash: int | None = None, username: str | None = None, phone: str | None = None, title: str | None = None, complete: bool = False, updated_at: datetime = utc_now(), usernames: tuple[str, ...] = (), username_observed_at: Mapping[str, datetime] | None = None, raw: Mapping[str, Any] | None = None) -> None
```

Persistent, normalized peer data learned while processing updates.

**Attributes:**

- **id** (<code>int</code>) – Telegram peer identifier.
- **kind** (<code>[PeerKind](/reference/python/miniproto/types/peerkind/)</code>) – Peer category used as part of the cache key.
- **access_hash** (<code>int | None</code>) – Optional hash needed to construct an input peer or channel.
- **username** (<code>str | None</code>) – Optional username observed in update entities.
- **phone** (<code>str | None</code>) – Optional phone number observed in a user entity.
- **title** (<code>str | None</code>) – Optional display title or user full name.
- **complete** (<code>bool</code>) – Whether the source was a full entity allowed to clear absent aliases.
- **updated_at** (<code>datetime</code>) – Observation timestamp, passed through until `to_peer_cache_entry` applies session-model timezone handling.
- **usernames** (<code>tuple[str, ...]</code>) – Active secondary usernames retained through cursor and storage projection.
- **username_observed_at** (<code>Mapping[str, datetime] | None</code>) – Per-alias observation times preserved through cursor projection, `None` denotes a newly observed entity.
- **raw** (<code>Mapping[str, Any] | None</code>) – Extra peer metadata, including minimal access hashes, message references and basic group versions.

## Public members

- [`to_peer_cache_entry()`](/reference/python/miniproto/updates/state/entityreference/to-peer-cache-entry/) — Convert this reference to the session peer-cache representation.
