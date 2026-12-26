---
title: "CHAT_SEND_WEBPAGE_FORBIDDEN"
description: "You can't send webpage previews to this chat."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:CHAT_SEND_WEBPAGE_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't send webpage previews to this chat.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/)

## Python error class

```python
from miniproto.errors import ChatSendWebpageForbidden
```

Public access: `miniproto.errors.ChatSendWebpageForbidden`.

[Schema sources](/reference/telegram/#provenance)
