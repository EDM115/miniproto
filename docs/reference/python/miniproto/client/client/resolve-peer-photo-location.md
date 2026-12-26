---
title: "miniproto.client.Client.resolve_peer_photo_location"
description: "Resolve a profile photo using the strongest permitted peer reference."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.client.Client.resolve_peer_photo_location"
source_path: "src/miniproto/client.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/client.py#L976"
aliases: ["miniproto.Client.resolve_peer_photo_location"]
module: "miniproto.client"
---

## `miniproto.client.Client.resolve_peer_photo_location()`

```python
resolve_peer_photo_location(peer: Peer | str | int, photo_id: int, *, big: bool = False) -> types.InputPeerPhotoFileLocation
```

Resolve a profile photo using the strongest permitted peer reference.

**Parameters:**

- **peer** (<code>[Peer](/reference/python/miniproto/types/peer/) | str | int</code>) – The owner of the profile picture.
- **photo_id** (<code>int</code>) – Telegram's identifier for the picture.
- **big** (<code>bool</code>) – Request the larger variant.

The returned location can be passed directly to `download_media`. An access hash from a minimal peer is restricted to this photo lookup.
