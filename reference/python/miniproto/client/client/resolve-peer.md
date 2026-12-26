# miniproto.client.Client.resolve_peer()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/resolve-peer/

## `miniproto.client.Client.resolve_peer()`

```python
resolve_peer(peer: Peer | str | int) -> Peer
```

Resolve a peer object, numeric ID, username, self alias or cached phone number.

**Parameters:**

- **peer** (<code>[Peer](https://edm115.github.io/miniproto/reference/python/miniproto/types/peer.md) | str | int</code>) – Existing peer, signed numeric ID, username or t.me URL, self alias such as `"me"`, or phone reference beginning with `+`. Phone lookup requires cached data. For numeric misses, user accounts look up up to 100 dialogs. Bots require an explicit peer kind or a signed chat ID.

**Returns:**

- <code>[Peer](https://edm115.github.io/miniproto/reference/python/miniproto/types/peer.md)</code> – A `Peer` identifying the conversation. Numeric and username lookup can return a peer without an access hash. Input-peer conversion rejects users/channels without one.

**Raises:**

- <code>Exception</code> – Propagates resolution failures such as missing access data or invalid usernames.
