# miniproto.peers.input_channel_from_peer()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/peers/input-channel-from-peer/

## `miniproto.peers.input_channel_from_peer()`

```python
input_channel_from_peer(peer: Peer) -> object
```

Convert a channel with a hash or source message to MTProto `InputChannel`.

**Raises:**

- <code>[NotFound](https://edm115.github.io/miniproto/reference/python/miniproto/errors/notfound.md)</code> – If `peer` is not an addressable channel.

**Parameters:**

- **peer** (<code>[Peer](https://edm115.github.io/miniproto/reference/python/miniproto/types/peer.md)</code>) – Resolved channel peer to convert.
