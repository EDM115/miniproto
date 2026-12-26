---
title: "RIGHTS_NOT_MODIFIED"
description: "The new admin rights are equal to the old rights, no change was made."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:RIGHTS_NOT_MODIFIED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The new admin rights are equal to the old rights, no change was made.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`bots.setBotBroadcastDefaultAdminRights()`](/reference/telegram/functions/bots/set-bot-broadcast-default-admin-rights/), [`bots.setBotGroupDefaultAdminRights()`](/reference/telegram/functions/bots/set-bot-group-default-admin-rights/)

## Python error class

```python
from miniproto.errors import RightsNotModified
```

Public access: `miniproto.errors.RightsNotModified`.

[Schema sources](/reference/telegram/#provenance)
