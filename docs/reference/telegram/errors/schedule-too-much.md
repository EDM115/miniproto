---
title: "SCHEDULE_TOO_MUCH"
description: "There are too many scheduled messages."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SCHEDULE_TOO_MUCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

There are too many scheduled messages.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/)

## Python error class

```python
from miniproto.errors import ScheduleTooMuch
```

Public access: `miniproto.errors.ScheduleTooMuch`.

[Schema sources](/reference/telegram/#provenance)
