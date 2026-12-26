---
title: "USER_ADMIN_INVALID"
description: "You're not an admin."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USER_ADMIN_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You're not an admin.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editBanned()`](/reference/telegram/functions/channels/edit-banned/)

## Python error class

```python
from miniproto.errors import UserAdminInvalid
```

Public access: `miniproto.errors.UserAdminInvalid`.

[Schema sources](/reference/telegram/#provenance)
