---
title: "CHAT_WRITE_FORBIDDEN"
description: "You can't write in this chat."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHAT_WRITE_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't write in this chat.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendReaction()`](/reference/telegram/functions/messages/send-reaction/)

## Python error class

```python
from miniproto.errors import ChatWriteForbidden
```

Public access: `miniproto.errors.ChatWriteForbidden`.

[Schema sources](/reference/telegram/#provenance)
