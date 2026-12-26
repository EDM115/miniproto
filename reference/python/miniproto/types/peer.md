# miniproto.types.Peer

Source: https://edm115.github.io/miniproto/reference/python/miniproto/types/peer/

## `miniproto.types.Peer`

```python
Peer(id: int, kind: PeerKind, access_hash: int | None = None, from_message: tuple[Peer, int] | None = None) -> None
```

Telegram peer reference suitable for high-level client operations.

**Attributes:**

- **id** (<code>int</code>) – Telegram peer identifier.
- **kind** (<code>[PeerKind](https://edm115.github.io/miniproto/reference/python/miniproto/types/peerkind.md)</code>) – Peer category: user, chat, channel or the current account.
- **access_hash** (<code>int | None</code>) – Optional Telegram access hash required for some peers.
- **from_message** (<code>tuple[[Peer](https://edm115.github.io/miniproto/reference/python/miniproto/types/peer.md), int] | None</code>) – Containing peer and message ID for a minimal user or channel without a full access hash.
