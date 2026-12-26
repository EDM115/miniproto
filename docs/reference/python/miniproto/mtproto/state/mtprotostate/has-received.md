---
title: "miniproto.mtproto.state.MTProtoState.has_received"
description: "Return whether this session still has a receipt for the given server message."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.mtproto.state.MTProtoState.has_received"
source_path: "src/miniproto/mtproto/state.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/mtproto/state.py#L310"
aliases: ["miniproto.mtproto.MTProtoState.has_received"]
module: "miniproto.mtproto.state"
---

## `miniproto.mtproto.state.MTProtoState.has_received()`

```python
has_received(msg_id: int) -> bool
```

Return whether this session still has a receipt for the given server message.

**Parameters:**

- **msg_id** (<code>int</code>) – Server-generated message identifier.
