---
title: "miniproto.peers.PeerCache.resolve_peer"
description: "Resolve a peer object, numeric ID, phone number, self alias or username."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.peers.PeerCache.resolve_peer"
source_path: "src/miniproto/peers.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/peers.py#L210"
module: "miniproto.peers"
---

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

- <code>[NotFound](/reference/python/miniproto/errors/notfound/)</code> – If the reference is empty or unknown, or a required access hash or source message is unavailable.
- <code>[RpcError](/reference/python/miniproto/errors/rpcerror/)</code> – If remote username resolution returns an unexpected result.

**Parameters:**

- **peer** (<code>[Peer](/reference/python/miniproto/types/peer/) | str | int</code>) – Existing peer, signed/numeric ID, self alias, phone or username.

**Returns:**

- <code>[Peer](/reference/python/miniproto/types/peer/)</code> – The resolved peer. Numeric, phone and username paths can return an entry without an access hash. `resolve_input_peer` checks it before constructing an input peer.
