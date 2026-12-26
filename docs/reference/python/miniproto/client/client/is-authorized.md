---
title: "miniproto.client.Client.is_authorized"
description: "Return whether the stored key has a known account login."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.client.Client.is_authorized"
source_path: "src/miniproto/client.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/client.py#L586"
aliases: ["miniproto.Client.is_authorized"]
module: "miniproto.client"
---

## `miniproto.client.Client.is_authorized()`

```python
is_authorized() -> bool
```

Return whether the stored key has a known account login.

This local check requires both the key and an account identity or a validated imported login. Use `get_me(refresh=True)` to check Telegram's current view.
