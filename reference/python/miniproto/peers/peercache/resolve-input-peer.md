# miniproto.peers.PeerCache.resolve_input_peer()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/peers/peercache/resolve-input-peer/

## `miniproto.peers.PeerCache.resolve_input_peer()`

```python
resolve_input_peer(peer: Peer | str | int) -> object
```

Resolve a reference then return the matching MTProto `InputPeer`.

**Raises:**

- <code>[NotFound](https://edm115.github.io/miniproto/reference/python/miniproto/errors/notfound.md)</code> – If resolution fails or the resolved peer needs an uncached hash.

**Parameters:**

- **peer** (<code>[Peer](https://edm115.github.io/miniproto/reference/python/miniproto/types/peer.md) | str | int</code>) – Any reference accepted by :meth:`resolve_peer`.
