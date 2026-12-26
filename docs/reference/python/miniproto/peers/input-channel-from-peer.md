---
title: "miniproto.peers.input_channel_from_peer"
description: "Convert a channel with a hash or source message to MTProto ``InputChannel``."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.peers.input_channel_from_peer"
source_path: "src/miniproto/peers.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/peers.py#L983"
module: "miniproto.peers"
---

## `miniproto.peers.input_channel_from_peer()`

```python
input_channel_from_peer(peer: Peer) -> object
```

Convert a channel with a hash or source message to MTProto `InputChannel`.

**Raises:**

- <code>[NotFound](/reference/python/miniproto/errors/notfound/)</code> – If `peer` is not an addressable channel.

**Parameters:**

- **peer** (<code>[Peer](/reference/python/miniproto/types/peer/)</code>) – Resolved channel peer to convert.
