---
title: "MESSAGE_NOT_MODIFIED"
description: "The provided message data is identical to the previous message data, the message wasn't modified."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MESSAGE_NOT_MODIFIED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided message data is identical to the previous message data, the message wasn't modified.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editInlineBotMessage()`](/reference/telegram/functions/messages/edit-inline-bot-message/), [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendReaction()`](/reference/telegram/functions/messages/send-reaction/)

## Python error class

```python
from miniproto.errors import MessageNotModified
```

Public access: `miniproto.errors.MessageNotModified`.

[Schema sources](/reference/telegram/#provenance)
