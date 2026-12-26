# miniproto.peers.PeerCache

Source: https://edm115.github.io/miniproto/reference/python/miniproto/peers/peercache/

## `miniproto.peers.PeerCache`

```python
PeerCache(config: ClientConfig, storage: SessionStorage, invoker: PeerInvoker) -> None
```

Revision-aware session peer cache with local and remote resolution paths.

Bind client configuration, mutable session storage and raw invocation.

**Parameters:**

- **config** (<code>[ClientConfig](https://edm115.github.io/miniproto/reference/python/miniproto/config/clientconfig.md)</code>) – Client configuration whose DC identifies loaded session state.
- **storage** (<code>[SessionStorage](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/sessionstorage.md)</code>) – Session storage supplying durable auth and peer domains.
- **invoker** (<code>PeerInvoker</code>) – Raw Telegram request callable for remote peer resolution.

## Public members

- [`get_me()`](https://edm115.github.io/miniproto/reference/python/miniproto/peers/peercache/get-me.md) — Return the authenticated user, reading cache unless `refresh` is true.
- [`resolve_peer()`](https://edm115.github.io/miniproto/reference/python/miniproto/peers/peercache/resolve-peer.md) — Resolve a peer object, numeric ID, phone number, self alias or username.
- [`resolve_peer_photo_location()`](https://edm115.github.io/miniproto/reference/python/miniproto/peers/peercache/resolve-peer-photo-location.md) — Build a profile photo location, allowing a minimal hash only inside this constructor.
- [`resolve_input_peer()`](https://edm115.github.io/miniproto/reference/python/miniproto/peers/peercache/resolve-input-peer.md) — Resolve a reference then return the matching MTProto `InputPeer`.
- [`remember_raw_entities()`](https://edm115.github.io/miniproto/reference/python/miniproto/peers/peercache/remember-raw-entities.md) — Extract peer-bearing raw objects and merge their cache entries durably.
- [`is_resolving_peer()`](https://edm115.github.io/miniproto/reference/python/miniproto/peers/peercache/is-resolving-peer.md) — Return whether the resolver already handles this request's response.
