---
title: "miniproto.mtproto.codec.RpcDropAnswer"
description: "Request cancellation of delivery of an earlier RPC response."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.mtproto.codec.RpcDropAnswer"
source_path: "src/miniproto/mtproto/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/mtproto/codec.py#L477"
aliases: ["miniproto.mtproto.RpcDropAnswer"]
module: "miniproto.mtproto.codec"
---

## `miniproto.mtproto.codec.RpcDropAnswer`

```python
RpcDropAnswer(req_msg_id: int) -> None
```

Request cancellation of delivery of an earlier RPC response.

**Attributes:**

- **req_msg_id** (<code>int</code>) – Original query's message ID.
