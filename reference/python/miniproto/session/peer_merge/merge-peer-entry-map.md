# miniproto.session.peer_merge.merge_peer_entry_map()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/peer_merge/merge-peer-entry-map/

## `miniproto.session.peer_merge.merge_peer_entry_map()`

```python
merge_peer_entry_map(existing: Iterable[PeerCacheEntry], incoming: Iterable[PeerCacheEntry]) -> dict[PeerKey, PeerCacheEntry]
```

Merge peer collections into a map keyed by kind and Telegram ID.

**Parameters:**

- **existing** (<code>Iterable[[PeerCacheEntry](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/peercacheentry.md)]</code>) – Current peer entries.
- **incoming** (<code>Iterable[[PeerCacheEntry](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/peercacheentry.md)]</code>) – New peer entries to merge.
