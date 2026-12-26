---
title: "CHAT_SEND_INLINE_FORBIDDEN"
description: "You can't send inline messages in this group."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHAT_SEND_INLINE_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't send inline messages in this group.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/)

## Python error class

```python
from miniproto.errors import ChatSendInlineForbidden
```

Public access: `miniproto.errors.ChatSendInlineForbidden`.

[Schema sources](/reference/telegram/#provenance)
