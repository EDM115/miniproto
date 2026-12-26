---
title: "RANDOM_ID_DUPLICATE"
description: "You provided a random ID that was already used."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "500:RANDOM_ID_DUPLICATE"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You provided a random ID that was already used.

## Error details

- code: 500
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/), [`messages.sendScheduledMessages()`](/reference/telegram/functions/messages/send-scheduled-messages/), [`messages.startBot()`](/reference/telegram/functions/messages/start-bot/), [`phone.requestCall()`](/reference/telegram/functions/phone/request-call/), [`updates.getDifference()`](/reference/telegram/functions/updates/get-difference/)

## Python error class

```python
from miniproto.errors import RandomIdDuplicate500
```

Public access: `miniproto.errors.RandomIdDuplicate500`.

[Schema sources](/reference/telegram/#provenance)
