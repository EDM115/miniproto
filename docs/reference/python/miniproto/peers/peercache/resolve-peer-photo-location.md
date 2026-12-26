---
title: "miniproto.peers.PeerCache.resolve_peer_photo_location"
description: "Build a profile photo location, allowing a minimal hash only inside this constructor."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.peers.PeerCache.resolve_peer_photo_location"
source_path: "src/miniproto/peers.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/peers.py#L233"
module: "miniproto.peers"
---

## `miniproto.peers.PeerCache.resolve_peer_photo_location()`

```python
resolve_peer_photo_location(peer: Peer | str | int, photo_id: int, *, big: bool = False) -> types.InputPeerPhotoFileLocation
```

Build a profile photo location, allowing a minimal hash only inside this constructor.

**Parameters:**

- **peer** (<code>[Peer](/reference/python/miniproto/types/peer/) | str | int</code>) – Reference accepted by :meth:`resolve_peer`.
- **photo_id** (<code>int</code>) – Identifier from the current user or chat profile photo.
- **big** (<code>bool</code>) – Request the larger profile photo.
