# miniproto.peers.input_user_from_peer()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/peers/input-user-from-peer/

## `miniproto.peers.input_user_from_peer()`

```python
input_user_from_peer(peer: Peer) -> object
```

Convert self or a user with a hash or source message to MTProto `InputUser`.

**Raises:**

- <code>[NotFound](https://edm115.github.io/miniproto/reference/python/miniproto/errors/notfound.md)</code> – If `peer` is not self or an addressable user.

**Parameters:**

- **peer** (<code>[Peer](https://edm115.github.io/miniproto/reference/python/miniproto/types/peer.md)</code>) – Self or resolved user peer to convert.
