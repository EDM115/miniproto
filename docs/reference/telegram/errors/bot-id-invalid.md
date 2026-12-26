---
title: "BOT_ID_INVALID"
description: "The specified bot ID is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOT_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified bot ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.confirmBotConnection()`](/reference/telegram/functions/account/confirm-bot-connection/), [`bots.getRequestedWebViewButton()`](/reference/telegram/functions/bots/get-requested-web-view-button/)

## Python error class

```python
from miniproto.errors import BotIdInvalid
```

Public access: `miniproto.errors.BotIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
