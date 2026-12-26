---
title: "CHAT_ID_GENERATE_FAILED"
description: "Failure while generating the chat ID."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "500:CHAT_ID_GENERATE_FAILED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Failure while generating the chat ID.

## Error details

- code: 500
- parameterized: no
- mapped methods: [`messages.createChat()`](/reference/telegram/functions/messages/create-chat/)

## Python error class

```python
from miniproto.errors import ChatIdGenerateFailed
```

Public access: `miniproto.errors.ChatIdGenerateFailed`.

[Schema sources](/reference/telegram/#provenance)
