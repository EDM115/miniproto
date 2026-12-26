---
title: "USER_IS_BOT"
description: "Bots can't send messages to other bots."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USER_IS_BOT"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Bots can't send messages to other bots.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.setTyping()`](/reference/telegram/functions/messages/set-typing/)

## Python error class

```python
from miniproto.errors import UserIsBot
```

Public access: `miniproto.errors.UserIsBot`.

[Schema sources](/reference/telegram/#provenance)
