---
title: "MANAGER_PERMISSION_MISSING"
description: "The specified manager bot does not have the [user](https://core.telegram.org/constructor/user).`bot_can_manage_bots` flag set."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MANAGER_PERMISSION_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified manager bot does not have the [user](https://core.telegram.org/constructor/user).`bot_can_manage_bots` flag set.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`bots.createBot()`](/reference/telegram/functions/bots/create-bot/)

## Python error class

```python
from miniproto.errors import ManagerPermissionMissing
```

Public access: `miniproto.errors.ManagerPermissionMissing`.

[Schema sources](/reference/telegram/#provenance)
