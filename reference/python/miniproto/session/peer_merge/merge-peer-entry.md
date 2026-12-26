# miniproto.session.peer_merge.merge_peer_entry()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/peer_merge/merge-peer-entry/

## `miniproto.session.peer_merge.merge_peer_entry()`

```python
merge_peer_entry(current: PeerCacheEntry, incoming: PeerCacheEntry) -> PeerCacheEntry
```

Apply incoming peer metadata without downgrading an access hash.

A full entry replaces raw metadata. Telegram's minimal users can only change the names and phone of another minimal user, whereas minimal channels authoritatively replace the title and usernames. Individual updates can explicitly replace names or phone without affecting the other fields. A full-observation revision survives partial merges, preserving knowledge of absent aliases.

**Parameters:**

- **current** (<code>[PeerCacheEntry](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/peercacheentry.md)</code>) – Existing canonical peer cache entry.
- **incoming** (<code>[PeerCacheEntry](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/peercacheentry.md)</code>) – New entry whose completeness marker determines whether missing aliases clear existing values.
