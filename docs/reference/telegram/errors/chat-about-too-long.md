---
title: "CHAT_ABOUT_TOO_LONG"
description: "Chat about too long."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHAT_ABOUT_TOO_LONG"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Chat about too long.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.createChannel()`](/reference/telegram/functions/channels/create-channel/), `channels.editAbout` (unavailable in this API snapshot), [`messages.editChatAbout()`](/reference/telegram/functions/messages/edit-chat-about/)

## Python error class

```python
from miniproto.errors import ChatAboutTooLong
```

Public access: `miniproto.errors.ChatAboutTooLong`.

[Schema sources](/reference/telegram/#provenance)
