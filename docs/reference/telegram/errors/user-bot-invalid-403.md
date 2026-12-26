---
title: "USER_BOT_INVALID"
description: "User accounts must provide the `bot` method parameter when calling this method. If there is no such method parameter, this method can only be invoked by bot accounts."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:USER_BOT_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

User accounts must provide the `bot` method parameter when calling this method. If there is no such method parameter, this method can only be invoked by bot accounts.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.setBotGuestChatResult()`](/reference/telegram/functions/messages/set-bot-guest-chat-result/), [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/)

## Python error class

```python
from miniproto.errors import UserBotInvalid403
```

Public access: `miniproto.errors.UserBotInvalid403`.

[Schema sources](/reference/telegram/#provenance)
