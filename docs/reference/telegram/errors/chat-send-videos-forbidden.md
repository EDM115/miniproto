---
title: "CHAT_SEND_VIDEOS_FORBIDDEN"
description: "You can't send videos in this chat."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:CHAT_SEND_VIDEOS_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't send videos in this chat.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/)

## Python error class

```python
from miniproto.errors import ChatSendVideosForbidden
```

Public access: `miniproto.errors.ChatSendVideosForbidden`.

[Schema sources](/reference/telegram/#provenance)
