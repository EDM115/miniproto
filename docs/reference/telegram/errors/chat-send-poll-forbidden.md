---
title: "CHAT_SEND_POLL_FORBIDDEN"
description: "You can't send polls in this chat."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:CHAT_SEND_POLL_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't send polls in this chat.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/)

## Python error class

```python
from miniproto.errors import ChatSendPollForbidden
```

Public access: `miniproto.errors.ChatSendPollForbidden`.

[Schema sources](/reference/telegram/#provenance)
