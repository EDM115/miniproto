---
title: "CHAT_SEND_ROUNDVIDEOS_FORBIDDEN"
description: "You can't send round videos to this chat."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:CHAT_SEND_ROUNDVIDEOS_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't send round videos to this chat.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/)

## Python error class

```python
from miniproto.errors import ChatSendRoundvideosForbidden
```

Public access: `miniproto.errors.ChatSendRoundvideosForbidden`.

[Schema sources](/reference/telegram/#provenance)
