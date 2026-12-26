---
title: "miniproto.mtproto.codec.RpcAnswerDropped"
description: "An RPC response removed from the server's outgoing queue."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.mtproto.codec.RpcAnswerDropped"
source_path: "src/miniproto/mtproto/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/mtproto/codec.py#L498"
aliases: ["miniproto.mtproto.RpcAnswerDropped"]
module: "miniproto.mtproto.codec"
---

## `miniproto.mtproto.codec.RpcAnswerDropped`

```python
RpcAnswerDropped(msg_id: int, seq_no: int, byte_count: int) -> None
```

An RPC response removed from the server's outgoing queue.

**Attributes:**

- **msg_id** (<code>int</code>) – Message ID of the dropped response.
- **seq_no** (<code>int</code>) – Sequence number of the dropped response.
- **byte_count** (<code>int</code>) – Serialized size of the dropped response.
