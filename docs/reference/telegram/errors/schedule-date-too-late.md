---
title: "SCHEDULE_DATE_TOO_LATE"
description: "You can't schedule a message this far in the future."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SCHEDULE_DATE_TOO_LATE"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't schedule a message this far in the future.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/)

## Python error class

```python
from miniproto.errors import ScheduleDateTooLate
```

Public access: `miniproto.errors.ScheduleDateTooLate`.

[Schema sources](/reference/telegram/#provenance)
