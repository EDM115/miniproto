---
title: "REPLY_MESSAGE_ID_INVALID"
description: "The specified reply-to message ID is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:REPLY_MESSAGE_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified reply-to message ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendScreenshotNotification()`](/reference/telegram/functions/messages/send-screenshot-notification/)

## Python error class

```python
from miniproto.errors import ReplyMessageIdInvalid
```

Public access: `miniproto.errors.ReplyMessageIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
