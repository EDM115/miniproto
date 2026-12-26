# miniproto.peers.PeerCache.resolve_peer()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/peers/peercache/resolve-peer/

## `miniproto.peers.PeerCache.resolve_peer()`

```python
resolve_peer(peer: Peer | str | int) -> Peer
```

Resolve a peer object, numeric ID, phone number, self alias or username.

Numeric IDs use cached peers first. Minimal users and channels can be addressed through the message in which they appeared. User accounts can fetch Telegram's internal users directly or seed from up to 100 dialogs including pinned chats. Bots can use a zero access hash for a known peer kind and never request dialogs. Usernames call Telegram when no fresh usable entry exists in the 24-hour cache. Phone references beginning with `+` use cached data only.

Positive IDs shared by several kinds prefer self, user, chat, then channel. Negative chat IDs use `-id`, channel and monoforum IDs use `-(1_000_000_000_000 + id)`. Secret chat IDs cannot be addressed as ordinary peers.

Public Telegram links and `tg:resolve` accept usernames and cached phone numbers. A `direct` link requires the channel's linked monoforum and never falls back to the public channel.

A supplied `Peer` with an access hash or source message must belong to this login. To resolve an ID under another login, supply only its kind and ID.

**Raises:**

- <code>[NotFound](https://edm115.github.io/miniproto/reference/python/miniproto/errors/notfound.md)</code> – If the reference is empty or unknown, or a required access hash or source message is unavailable.
- <code>[RpcError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror.md)</code> – If remote username resolution returns an unexpected result.

**Parameters:**

- **peer** (<code>[Peer](https://edm115.github.io/miniproto/reference/python/miniproto/types/peer.md) | str | int</code>) – Existing peer, signed/numeric ID, self alias, phone or username.

**Returns:**

- <code>[Peer](https://edm115.github.io/miniproto/reference/python/miniproto/types/peer.md)</code> – The resolved peer. Numeric, phone and username paths can return an entry without an access hash. `resolve_input_peer` checks it before constructing an input peer.
