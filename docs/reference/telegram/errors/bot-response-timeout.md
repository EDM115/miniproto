---
title: "BOT_RESPONSE_TIMEOUT"
description: "A timeout occurred while fetching data from the bot."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOT_RESPONSE_TIMEOUT"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A timeout occurred while fetching data from the bot.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getBotCallbackAnswer()`](/reference/telegram/functions/messages/get-bot-callback-answer/), [`messages.getInlineBotResults()`](/reference/telegram/functions/messages/get-inline-bot-results/)

## Python error class

```python
from miniproto.errors import BotResponseTimeout
```

Public access: `miniproto.errors.BotResponseTimeout`.

[Schema sources](/reference/telegram/#provenance)
