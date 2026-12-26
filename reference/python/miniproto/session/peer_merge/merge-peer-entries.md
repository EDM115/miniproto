# miniproto.session.peer_merge.merge_peer_entries()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/peer_merge/merge-peer-entries/

## `miniproto.session.peer_merge.merge_peer_entries()`

```python
merge_peer_entries(existing: Iterable[PeerCacheEntry], incoming: Iterable[PeerCacheEntry]) -> tuple[PeerCacheEntry, ...]
```

Merge peer collections into canonical map insertion order.

**Parameters:**

- **existing** (<code>Iterable[[PeerCacheEntry](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/peercacheentry.md)]</code>) – Current peer entries in canonical order.
- **incoming** (<code>Iterable[[PeerCacheEntry](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/peercacheentry.md)]</code>) – New peer entries to merge.
