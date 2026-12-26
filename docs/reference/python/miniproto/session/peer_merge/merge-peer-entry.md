---
title: "miniproto.session.peer_merge.merge_peer_entry"
description: "Apply incoming peer metadata without downgrading an access hash."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.session.peer_merge.merge_peer_entry"
source_path: "src/miniproto/session/peer_merge.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/session/peer_merge.py#L43"
module: "miniproto.session.peer_merge"
---

## `miniproto.session.peer_merge.merge_peer_entry()`

```python
merge_peer_entry(current: PeerCacheEntry, incoming: PeerCacheEntry) -> PeerCacheEntry
```

Apply incoming peer metadata without downgrading an access hash.

A full entry replaces raw metadata. Telegram's minimal users can only change the names and phone of another minimal user, whereas minimal channels authoritatively replace the title and usernames. Individual updates can explicitly replace names or phone without affecting the other fields. A full-observation revision survives partial merges, preserving knowledge of absent aliases.

**Parameters:**

- **current** (<code>[PeerCacheEntry](/reference/python/miniproto/session/models/peercacheentry/)</code>) – Existing canonical peer cache entry.
- **incoming** (<code>[PeerCacheEntry](/reference/python/miniproto/session/models/peercacheentry/)</code>) – New entry whose completeness marker determines whether missing aliases clear existing values.
