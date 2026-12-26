---
title: "BOT_APP_INVALID"
description: "The specified bot app is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOT_APP_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified bot app is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getBotApp()`](/reference/telegram/functions/messages/get-bot-app/), [`messages.requestAppWebView()`](/reference/telegram/functions/messages/request-app-web-view/)

## Python error class

```python
from miniproto.errors import BotAppInvalid
```

Public access: `miniproto.errors.BotAppInvalid`.

[Schema sources](/reference/telegram/#provenance)
