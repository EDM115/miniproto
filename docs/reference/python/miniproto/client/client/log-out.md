---
title: "miniproto.client.Client.log_out"
description: "End this Telegram authorization and discard login-scoped state, retaining future authentication tokens."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.client.Client.log_out"
source_path: "src/miniproto/client.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/client.py#L593"
aliases: ["miniproto.Client.log_out"]
module: "miniproto.client"
---

## `miniproto.client.Client.log_out()`

```python
log_out() -> None
```

End this Telegram authorization and discard login-scoped state, retaining future authentication tokens.

This operation invalidates the signed-in session. Use `disconnect` to close connections while retaining the login.
