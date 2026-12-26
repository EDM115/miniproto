# miniproto.peers.input_peer_from_peer()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/peers/input-peer-from-peer/

## `miniproto.peers.input_peer_from_peer()`

```python
input_peer_from_peer(peer: Peer) -> object
```

Convert a resolved peer to its MTProto `InputPeer` representation.

Self and basic chats need no hash. Users and channels need an access hash or source message.

**Raises:**

- <code>[NotFound](https://edm115.github.io/miniproto/reference/python/miniproto/errors/notfound.md)</code> – If the peer kind is unsupported or its required hash is absent.

**Parameters:**

- **peer** (<code>[Peer](https://edm115.github.io/miniproto/reference/python/miniproto/types/peer.md)</code>) – Resolved public peer to convert.
