---
title: "GAME_BOT_INVALID"
description: "Bots can't send another bot's game."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:GAME_BOT_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Bots can't send another bot's game.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/)

## Python error class

```python
from miniproto.errors import GameBotInvalid
```

Public access: `miniproto.errors.GameBotInvalid`.

[Schema sources](/reference/telegram/#provenance)
