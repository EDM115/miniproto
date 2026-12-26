---
title: "miniproto.updates.state.UpdateCursor"
description: "Immutable global and per-channel update state persisted in a session record."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.updates.state.UpdateCursor"
source_path: "src/miniproto/updates/state.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/updates/state.py#L115"
aliases: ["miniproto.updates.UpdateCursor"]
module: "miniproto.updates.state"
---

## `miniproto.updates.state.UpdateCursor`

```python
UpdateCursor(pts: int = 0, qts: int = 0, seq: int = 0, date: datetime = utc_now(), channel_cursors: tuple[ChannelUpdateCursor, ...] = (), entities: tuple[EntityReference, ...] = (), duplicate_keys: tuple[str, ...] = ()) -> None
```

Immutable global and per-channel update state persisted in a session record.

`duplicate_keys` retains a bounded recent-history window for best-effort duplicate suppression. `entities` holds a peer snapshot when requested. A client can also recover channel access hashes directly from session storage.

**Attributes:**

- **pts** (<code>int</code>) – Global persistent timestamp.
- **qts** (<code>int</code>) – Secondary event counter for secret chats, bots and other QTS updates.
- **seq** (<code>int</code>) – Global sequence number.
- **date** (<code>datetime</code>) – Global-state timestamp. `with_state` coerces replacements, direct construction retains the supplied value.
- **channel_cursors** (<code>tuple[ChannelUpdateCursor, ...]</code>) – Independent channel PTS states.
- **entities** (<code>tuple[[EntityReference](/reference/python/miniproto/updates/state/entityreference/), ...]</code>) – Cached peer references, empty when `sync_state(include_entities=False)` requests counters only.
- **duplicate_keys** (<code>tuple[str, ...]</code>) – Recent raw-update identity keys.

## Public members

- [`from_record()`](/reference/python/miniproto/updates/state/updatecursor/from-record/) — Build a cursor from persisted session state and bounded update metadata.
- [`to_update_state()`](/reference/python/miniproto/updates/state/updatecursor/to-update-state/) — Convert the global cursor fields to the session model's `UpdateState`.
- [`with_state()`](/reference/python/miniproto/updates/state/updatecursor/with-state/) — Return a cursor with selected global state fields replaced.
- [`channel_cursor()`](/reference/python/miniproto/updates/state/updatecursor/channel-cursor/) — Return the channel cursor or a zero-PTS cursor when this channel is not known.
- [`with_channel_state()`](/reference/python/miniproto/updates/state/updatecursor/with-channel-state/) — Return a cursor with one channel's PTS state replaced or added.
- [`with_initial_channels()`](/reference/python/miniproto/updates/state/updatecursor/with-initial-channels/) — Seed all missing channel cursors from one server snapshot in a single pass.
- [`with_entities()`](/reference/python/miniproto/updates/state/updatecursor/with-entities/) — Return a cursor with incoming entities merged by peer kind and identifier.
- [`with_duplicate_keys()`](/reference/python/miniproto/updates/state/updatecursor/with-duplicate-keys/) — Return a cursor with the supplied persisted duplicate-key sequence.
