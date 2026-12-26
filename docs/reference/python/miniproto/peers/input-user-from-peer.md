---
title: "miniproto.peers.input_user_from_peer"
description: "Convert self or a user with a hash or source message to MTProto ``InputUser``."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.peers.input_user_from_peer"
source_path: "src/miniproto/peers.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/peers.py#L963"
module: "miniproto.peers"
---

## `miniproto.peers.input_user_from_peer()`

```python
input_user_from_peer(peer: Peer) -> object
```

Convert self or a user with a hash or source message to MTProto `InputUser`.

**Raises:**

- <code>[NotFound](/reference/python/miniproto/errors/notfound/)</code> – If `peer` is not self or an addressable user.

**Parameters:**

- **peer** (<code>[Peer](/reference/python/miniproto/types/peer/)</code>) – Self or resolved user peer to convert.
