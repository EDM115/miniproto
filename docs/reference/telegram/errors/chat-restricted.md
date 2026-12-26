---
title: "CHAT_RESTRICTED"
description: "You can't send messages in this chat, you were restricted."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHAT_RESTRICTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't send messages in this chat, you were restricted.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.uploadMedia()`](/reference/telegram/functions/messages/upload-media/)

## Python error class

```python
from miniproto.errors import ChatRestricted
```

Public access: `miniproto.errors.ChatRestricted`.

[Schema sources](/reference/telegram/#provenance)
