---
title: "miniproto.mtproto.codec.DestroyAuthKeyResult"
description: "Server result for ``destroy_auth_key``."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.mtproto.codec.DestroyAuthKeyResult"
source_path: "src/miniproto/mtproto/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/mtproto/codec.py#L451"
aliases: ["miniproto.mtproto.DestroyAuthKeyResult"]
module: "miniproto.mtproto.codec"
---

## `miniproto.mtproto.codec.DestroyAuthKeyResult`

```python
DestroyAuthKeyResult(status: Literal['ok', 'none', 'fail']) -> None
```

Server result for `destroy_auth_key`.

**Attributes:**

- **status** (<code>Literal['ok', 'none', 'fail']</code>) – Whether the key was destroyed, absent or could not be destroyed.
