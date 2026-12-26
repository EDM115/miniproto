---
title: "miniproto.types.Peer"
description: "Telegram peer reference suitable for high-level client operations."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.types.Peer"
source_path: "src/miniproto/types.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/types.py#L20"
aliases: ["miniproto.Peer"]
module: "miniproto.types"
---

## `miniproto.types.Peer`

```python
Peer(id: int, kind: PeerKind, access_hash: int | None = None, from_message: tuple[Peer, int] | None = None) -> None
```

Telegram peer reference suitable for high-level client operations.

**Attributes:**

- **id** (<code>int</code>) – Telegram peer identifier.
- **kind** (<code>[PeerKind](/reference/python/miniproto/types/peerkind/)</code>) – Peer category: user, chat, channel or the current account.
- **access_hash** (<code>int | None</code>) – Optional Telegram access hash required for some peers.
- **from_message** (<code>tuple[[Peer](/reference/python/miniproto/types/peer/), int] | None</code>) – Containing peer and message ID for a minimal user or channel without a full access hash.
