---
title: "USER_BLOCKED"
description: "User blocked."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USER_BLOCKED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

User blocked.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/), [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/)

## Python error class

```python
from miniproto.errors import UserBlocked
```

Public access: `miniproto.errors.UserBlocked`.

[Schema sources](/reference/telegram/#provenance)
