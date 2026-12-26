# miniproto.peers.PeerCache.resolve_peer_photo_location()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/peers/peercache/resolve-peer-photo-location/

## `miniproto.peers.PeerCache.resolve_peer_photo_location()`

```python
resolve_peer_photo_location(peer: Peer | str | int, photo_id: int, *, big: bool = False) -> types.InputPeerPhotoFileLocation
```

Build a profile photo location, allowing a minimal hash only inside this constructor.

**Parameters:**

- **peer** (<code>[Peer](https://edm115.github.io/miniproto/reference/python/miniproto/types/peer.md) | str | int</code>) – Reference accepted by :meth:`resolve_peer`.
- **photo_id** (<code>int</code>) – Identifier from the current user or chat profile photo.
- **big** (<code>bool</code>) – Request the larger profile photo.
