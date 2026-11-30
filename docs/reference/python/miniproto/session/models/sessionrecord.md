---
title: "miniproto.session.models.SessionRecord"
description: "Complete versioned session state with frozen, shallow collection snapshots."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.session.models.SessionRecord"
source_path: "src/miniproto/session/models.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/session/models.py#L226"
aliases: ["miniproto.SessionRecord","miniproto.session.SessionRecord"]
module: "miniproto.session.models"
---

## `miniproto.session.models.SessionRecord`

```python
SessionRecord(version: int = SESSION_RECORD_VERSION, dc_id: int | None = None, auth_key: AuthKey | None = None, dc_options: tuple[DCOption, ...] = (), user: UserIdentity | None = None, update_state: UpdateState = UpdateState(), peers: tuple[PeerCacheEntry, ...] = (), metadata: Mapping[str, Any] = dict()) -> None
```

Complete versioned session state with frozen, shallow collection snapshots.

**Attributes:**

- **version** (<code>int</code>) – Session-record schema version, only the current version is accepted.
- **dc_id** (<code>int | None</code>) – Optional active data-centre identifier.
- **auth_key** (<code>[AuthKey](/reference/python/miniproto/session/models/authkey/) | None</code>) – Optional active authorization key.
- **dc_options** (<code>tuple[[DCOption](/reference/python/miniproto/session/models/dcoption/), ...]</code>) – Immutable configured endpoint sequence.
- **user** (<code>[UserIdentity](/reference/python/miniproto/session/models/useridentity/) | None</code>) – Optional authenticated account identity.
- **update_state** (<code>[UpdateState](/reference/python/miniproto/session/models/updatestate/)</code>) – Update cursors, defaulting to an empty state.
- **peers** (<code>tuple[[PeerCacheEntry](/reference/python/miniproto/session/models/peercacheentry/), ...]</code>) – Immutable cached peer sequence.
- **metadata** (<code>Mapping[str, Any]</code>) – Shallow-copied extension mapping, hidden from `repr`; nested values remain mutable.

Update counters default to zero and the update date defaults to current UTC time. Other optional domains start absent or empty.

**Raises:**

- <code>ValueError</code> – If the version is unsupported or configured DC is invalid.
