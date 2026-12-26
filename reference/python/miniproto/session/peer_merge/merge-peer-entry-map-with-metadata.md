# miniproto.session.peer_merge.merge_peer_entry_map_with_metadata()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/peer_merge/merge-peer-entry-map-with-metadata/

## `miniproto.session.peer_merge.merge_peer_entry_map_with_metadata()`

```python
merge_peer_entry_map_with_metadata(existing: Iterable[PeerCacheEntry], incoming: Iterable[PeerCacheEntry]) -> PeerEntryMapMerge
```

Merge entries and report affected, canonical and newly appended keys.

Self entries replace an equivalent user key, preserving the cache's single
canonical representation for the authenticated account.

**Parameters:**

- **existing** (<code>Iterable[[PeerCacheEntry](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/peercacheentry.md)]</code>) – Current peer entries in insertion order.
- **incoming** (<code>Iterable[[PeerCacheEntry](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/peercacheentry.md)]</code>) – New peer entries whose effects are tracked.
