---
title: "BOT_GAMES_DISABLED"
description: "Games can't be sent to channels."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOT_GAMES_DISABLED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Games can't be sent to channels.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/)

## Python error class

```python
from miniproto.errors import BotGamesDisabled
```

Public access: `miniproto.errors.BotGamesDisabled`.

[Schema sources](/reference/telegram/#provenance)
