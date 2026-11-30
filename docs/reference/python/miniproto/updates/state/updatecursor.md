---
title: "miniproto.updates.state.UpdateCursor"
description: "Immutable global and per-channel update state persisted in a session record."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.updates.state.UpdateCursor"
source_path: "src/miniproto/updates/state.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/updates/state.py#L111"
aliases: ["miniproto.updates.UpdateCursor"]
module: "miniproto.updates.state"
---

## `miniproto.updates.state.UpdateCursor`

```python
UpdateCursor(pts: int = 0, qts: int = 0, seq: int = 0, date: datetime = utc_now(), channel_cursors: tuple[ChannelUpdateCursor, ...] = (), entities: tuple[EntityReference, ...] = (), duplicate_keys: tuple[str, ...] = ()) -> None
```

Immutable global and per-channel update state persisted in a session record.

`duplicate_keys` retains a bounded recent-history window for best-effort duplicate suppression. `entities` supplies access hashes needed for channel gap recovery.

**Attributes:**

- **pts** (<code>int</code>) – Global persistent timestamp.
- **qts** (<code>int</code>) – Secret-chat persistent timestamp.
- **seq** (<code>int</code>) – Global sequence number.
- **date** (<code>datetime</code>) – Global-state timestamp. `with_state` coerces replacements, direct construction retains the supplied value.
- **channel_cursors** (<code>tuple[ChannelUpdateCursor, ...]</code>) – Independent channel PTS states.
- **entities** (<code>tuple[[EntityReference](/reference/python/miniproto/updates/state/entityreference/), ...]</code>) – Peer references observed while processing updates.
- **duplicate_keys** (<code>tuple[str, ...]</code>) – Recent raw-update identity keys.
