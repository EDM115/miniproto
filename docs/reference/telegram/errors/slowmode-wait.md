---
title: "SLOWMODE_WAIT_%d"
description: "Slowmode is enabled in this chat: wait %d seconds before sending another message to this chat."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "420:SLOWMODE_WAIT_%d"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Slowmode is enabled in this chat: wait %d seconds before sending another message to this chat.

## Error details

- code: 420
- parameterized: yes
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/)

## Python error class

```python
from miniproto.errors import SlowmodeWait
```

Public access: `miniproto.errors.SlowmodeWait`.

[Schema sources](/reference/telegram/#provenance)
