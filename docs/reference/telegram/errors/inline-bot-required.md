---
title: "INLINE_BOT_REQUIRED"
description: "Only the inline bot can edit message."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:INLINE_BOT_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Only the inline bot can edit message.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/)

## Python error class

```python
from miniproto.errors import InlineBotRequired
```

Public access: `miniproto.errors.InlineBotRequired`.

[Schema sources](/reference/telegram/#provenance)
