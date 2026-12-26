---
title: "CHAT_ACTION_FORBIDDEN"
description: "You cannot execute this action."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:CHAT_ACTION_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You cannot execute this action.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.deleteFactCheck()`](/reference/telegram/functions/messages/delete-fact-check/), [`messages.editFactCheck()`](/reference/telegram/functions/messages/edit-fact-check/)

## Python error class

```python
from miniproto.errors import ChatActionForbidden
```

Public access: `miniproto.errors.ChatActionForbidden`.

[Schema sources](/reference/telegram/#provenance)
