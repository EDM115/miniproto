---
title: "miniproto.mtproto.codec.DestroySessionResult"
description: "Server reply identifying the session whose deletion was requested."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.mtproto.codec.DestroySessionResult"
source_path: "src/miniproto/mtproto/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/mtproto/codec.py#L369"
aliases: ["miniproto.mtproto.DestroySessionResult"]
module: "miniproto.mtproto.codec"
---

## `miniproto.mtproto.codec.DestroySessionResult`

```python
DestroySessionResult(session_id: int, destroyed: bool) -> None
```

Server reply identifying the session whose deletion was requested.

**Parameters:**

- **session_id** (<code>int</code>) – Identifier of the target session.
- **destroyed** (<code>bool</code>) – Whether the server removed the session.
