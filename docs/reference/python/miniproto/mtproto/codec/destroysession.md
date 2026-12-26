---
title: "miniproto.mtproto.codec.DestroySession"
description: "Ask the server to forget another session using the same authorization key."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.mtproto.codec.DestroySession"
source_path: "src/miniproto/mtproto/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/mtproto/codec.py#L422"
aliases: ["miniproto.mtproto.DestroySession"]
module: "miniproto.mtproto.codec"
---

## `miniproto.mtproto.codec.DestroySession`

```python
DestroySession(session_id: int) -> None
```

Ask the server to forget another session using the same authorization key.

**Attributes:**

- **session_id** (<code>int</code>) – Identifier of the inactive session.
