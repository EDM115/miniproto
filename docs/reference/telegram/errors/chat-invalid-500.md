---
title: "CHAT_INVALID"
description: "Invalid chat."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "500:CHAT_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Invalid chat.

## Error details

- code: 500
- parameterized: no
- mapped methods: [`channels.createChannel()`](/reference/telegram/functions/channels/create-channel/), [`messages.migrateChat()`](/reference/telegram/functions/messages/migrate-chat/)

## Python error class

```python
from miniproto.errors import ChatInvalid500
```

Public access: `miniproto.errors.ChatInvalid500`.

[Schema sources](/reference/telegram/#provenance)
