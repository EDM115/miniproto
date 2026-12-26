---
title: "CHAT_TITLE_EMPTY"
description: "No chat title provided."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHAT_TITLE_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

No chat title provided.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.createChannel()`](/reference/telegram/functions/channels/create-channel/), [`channels.editTitle()`](/reference/telegram/functions/channels/edit-title/), [`messages.createChat()`](/reference/telegram/functions/messages/create-chat/), [`messages.editChatTitle()`](/reference/telegram/functions/messages/edit-chat-title/)

## Python error class

```python
from miniproto.errors import ChatTitleEmpty
```

Public access: `miniproto.errors.ChatTitleEmpty`.

[Schema sources](/reference/telegram/#provenance)
