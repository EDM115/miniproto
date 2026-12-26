# miniproto.session.peer_merge.PeerEntryMapMerge

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/peer_merge/peerentrymapmerge/

## `miniproto.session.peer_merge.PeerEntryMapMerge`

```python
PeerEntryMapMerge(entries: dict[PeerKey, PeerCacheEntry], affected_keys: tuple[PeerKey, ...], canonical_affected_keys: tuple[PeerKey, ...], appended_keys: tuple[PeerKey, ...]) -> None
```

Merged peer map plus keys needed for incremental index reconciliation.

**Attributes:**

- **entries** (<code>dict[[PeerKey](https://edm115.github.io/miniproto/reference/python/miniproto/session/peer_merge/peerkey.md), [PeerCacheEntry](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/peercacheentry.md)]</code>) – Canonical peer map after applying incoming entries.
- **affected_keys** (<code>tuple[[PeerKey](https://edm115.github.io/miniproto/reference/python/miniproto/session/peer_merge/peerkey.md), ...]</code>) – Input keys whose updates may require index reconciliation.
- **canonical_affected_keys** (<code>tuple[[PeerKey](https://edm115.github.io/miniproto/reference/python/miniproto/session/peer_merge/peerkey.md), ...]</code>) – Existing canonical keys affected by updates.
- **appended_keys** (<code>tuple[[PeerKey](https://edm115.github.io/miniproto/reference/python/miniproto/session/peer_merge/peerkey.md), ...]</code>) – Canonical keys newly appended to the map.
