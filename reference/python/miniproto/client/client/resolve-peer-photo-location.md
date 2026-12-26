# miniproto.client.Client.resolve_peer_photo_location()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/resolve-peer-photo-location/

## `miniproto.client.Client.resolve_peer_photo_location()`

```python
resolve_peer_photo_location(peer: Peer | str | int, photo_id: int, *, big: bool = False) -> types.InputPeerPhotoFileLocation
```

Resolve a profile photo using the strongest permitted peer reference.

**Parameters:**

- **peer** (<code>[Peer](https://edm115.github.io/miniproto/reference/python/miniproto/types/peer.md) | str | int</code>) – The owner of the profile picture.
- **photo_id** (<code>int</code>) – Telegram's identifier for the picture.
- **big** (<code>bool</code>) – Request the larger variant.

The returned location can be passed directly to `download_media`. An access hash from a minimal peer is restricted to this photo lookup.
