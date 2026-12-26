---
title: "BOT_BUSINESS_MISSING"
description: "The specified bot is not a business bot (the [user](https://core.telegram.org/constructor/user).`bot_business` flag is not set)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOT_BUSINESS_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified bot is not a business bot (the [user](https://core.telegram.org/constructor/user).`bot_business` flag is not set).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.updateConnectedBot()`](/reference/telegram/functions/account/update-connected-bot/)

## Python error class

```python
from miniproto.errors import BotBusinessMissing
```

Public access: `miniproto.errors.BotBusinessMissing`.

[Schema sources](/reference/telegram/#provenance)
