---
title: "CHAT_ADMIN_INVITE_REQUIRED"
description: "You do not have the rights to do this."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:CHAT_ADMIN_INVITE_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You do not have the rights to do this.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/)

## Python error class

```python
from miniproto.errors import ChatAdminInviteRequired
```

Public access: `miniproto.errors.ChatAdminInviteRequired`.

[Schema sources](/reference/telegram/#provenance)
