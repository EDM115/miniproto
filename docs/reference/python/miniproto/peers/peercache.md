---
title: "miniproto.peers.PeerCache"
description: "Revision-aware session peer cache with local and remote resolution paths."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.peers.PeerCache"
source_path: "src/miniproto/peers.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/peers.py#L135"
module: "miniproto.peers"
---

## `miniproto.peers.PeerCache`

```python
PeerCache(config: ClientConfig, storage: SessionStorage, invoker: PeerInvoker) -> None
```

Revision-aware session peer cache with local and remote resolution paths.

Bind client configuration, mutable session storage and raw invocation.

**Parameters:**

- **config** (<code>[ClientConfig](/reference/python/miniproto/config/clientconfig/)</code>) – Client configuration whose DC identifies loaded session state.
- **storage** (<code>[SessionStorage](/reference/python/miniproto/session/storage/sessionstorage/)</code>) – Session storage supplying durable auth and peer domains.
- **invoker** (<code>PeerInvoker</code>) – Raw Telegram request callable for remote peer resolution.

## Public members

- [`get_me()`](/reference/python/miniproto/peers/peercache/get-me/) — Return the authenticated user, reading cache unless `refresh` is true.
- [`resolve_peer()`](/reference/python/miniproto/peers/peercache/resolve-peer/) — Resolve a peer object, numeric ID, phone number, self alias or username.
- [`resolve_peer_photo_location()`](/reference/python/miniproto/peers/peercache/resolve-peer-photo-location/) — Build a profile photo location, allowing a minimal hash only inside this constructor.
- [`resolve_input_peer()`](/reference/python/miniproto/peers/peercache/resolve-input-peer/) — Resolve a reference then return the matching MTProto `InputPeer`.
- [`remember_raw_entities()`](/reference/python/miniproto/peers/peercache/remember-raw-entities/) — Extract peer-bearing raw objects and merge their cache entries durably.
- [`is_resolving_peer()`](/reference/python/miniproto/peers/peercache/is-resolving-peer/) — Return whether the resolver already handles this request's response.
