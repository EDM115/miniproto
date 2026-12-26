---
title: "USERS_TOO_FEW"
description: "Not enough users (to create a chat, for example)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USERS_TOO_FEW"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Not enough users (to create a chat, for example).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.createChat()`](/reference/telegram/functions/messages/create-chat/)

## Python error class

```python
from miniproto.errors import UsersTooFew
```

Public access: `miniproto.errors.UsersTooFew`.

[Schema sources](/reference/telegram/#provenance)
