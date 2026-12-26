---
title: "BOT_FORUM_CREATE_FORBIDDEN"
description: "Since the bot's user.bot_forum_can_manage_topics flag is **not** set, the user cannot create or modify bot forum topics."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:BOT_FORUM_CREATE_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Since the bot's user.bot_forum_can_manage_topics flag is **not** set, the user cannot create or modify bot forum topics.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.createForumTopic()`](/reference/telegram/functions/messages/create-forum-topic/)

## Python error class

```python
from miniproto.errors import BotForumCreateForbidden
```

Public access: `miniproto.errors.BotForumCreateForbidden`.

[Schema sources](/reference/telegram/#provenance)
