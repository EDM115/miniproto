---
title: "CHAT_SEND_GAME_FORBIDDEN"
description: "You can't send a game to this chat."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:CHAT_SEND_GAME_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't send a game to this chat.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/)

## Python error class

```python
from miniproto.errors import ChatSendGameForbidden
```

Public access: `miniproto.errors.ChatSendGameForbidden`.

[Schema sources](/reference/telegram/#provenance)
