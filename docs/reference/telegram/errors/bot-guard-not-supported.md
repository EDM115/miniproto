---
title: "BOT_GUARD_NOT_SUPPORTED"
description: "This bot is not designated as a \"join guard\" bot. This method is only available to bots that mediate user joins to chats. ."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:BOT_GUARD_NOT_SUPPORTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This bot is not designated as a "join guard" bot. This method is only available to bots that mediate user joins to chats. .

## Error details

- code: 403
- parameterized: no
- mapped methods: [`bots.setJoinChatResults()`](/reference/telegram/functions/bots/set-join-chat-results/)

## Python error class

```python
from miniproto.errors import BotGuardNotSupported
```

Public access: `miniproto.errors.BotGuardNotSupported`.

[Schema sources](/reference/telegram/#provenance)
