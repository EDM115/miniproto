---
title: "CHAT_FORWARDS_RESTRICTED"
description: "You can't forward messages from a protected chat."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHAT_FORWARDS_RESTRICTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't forward messages from a protected chat.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/)

## Python error class

```python
from miniproto.errors import ChatForwardsRestricted
```

Public access: `miniproto.errors.ChatForwardsRestricted`.

[Schema sources](/reference/telegram/#provenance)
