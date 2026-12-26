# miniproto.session.peer_merge

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/peer_merge/

## `miniproto.session.peer_merge`

Merge durable peer entries according to full-entity and partial-entity metadata rules.

## Types and constants

- [`PeerKey`](https://edm115.github.io/miniproto/reference/python/miniproto/session/peer_merge/peerkey.md) — Public attribute `miniproto.session.peer_merge.PeerKey`.

## Classes

- [`PeerEntryMapMerge`](https://edm115.github.io/miniproto/reference/python/miniproto/session/peer_merge/peerentrymapmerge.md) — Merged peer map plus keys needed for incremental index reconciliation.

## Functions

- [`merge_peer_entry()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/peer_merge/merge-peer-entry.md) — Apply incoming peer metadata without downgrading an access hash.
- [`merge_peer_entries()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/peer_merge/merge-peer-entries.md) — Merge peer collections into canonical map insertion order.
- [`merge_peer_entry_map()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/peer_merge/merge-peer-entry-map.md) — Merge peer collections into a map keyed by kind and Telegram ID.
- [`merge_peer_entry_map_with_metadata()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/peer_merge/merge-peer-entry-map-with-metadata.md) — Merge entries and report affected, canonical and newly appended keys.
