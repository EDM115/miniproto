---
title: "BOT_APP_BOT_INVALID"
description: "The bot_id passed in the inputBotAppShortName constructor is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOT_APP_BOT_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The bot_id passed in the inputBotAppShortName constructor is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getBotApp()`](/reference/telegram/functions/messages/get-bot-app/), [`messages.requestAppWebView()`](/reference/telegram/functions/messages/request-app-web-view/)

## Python error class

```python
from miniproto.errors import BotAppBotInvalid
```

Public access: `miniproto.errors.BotAppBotInvalid`.

[Schema sources](/reference/telegram/#provenance)
