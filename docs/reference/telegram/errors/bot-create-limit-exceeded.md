---
title: "BOT_CREATE_LIMIT_EXCEEDED"
description: "The current user already owns the maximum allowed number of owned bots, as specified by [`bots_create_limit_default` &raquo;](https://core.telegram.org/api/config#bots-create-limit-default) and [`bots_create_limit_premium` &raquo;](https://core.telegram.org/api/config#bots-create-limit-premium); if the current user doesn't have Telegram Premium, upgrading to Premium will allow them to create more bots."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOT_CREATE_LIMIT_EXCEEDED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The current user already owns the maximum allowed number of owned bots, as specified by [`bots_create_limit_default` &raquo;](https://core.telegram.org/api/config#bots-create-limit-default) and [`bots_create_limit_premium` &raquo;](https://core.telegram.org/api/config#bots-create-limit-premium); if the current user doesn't have Telegram Premium, upgrading to Premium will allow them to create more bots.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`bots.createBot()`](/reference/telegram/functions/bots/create-bot/)

## Python error class

```python
from miniproto.errors import BotCreateLimitExceeded
```

Public access: `miniproto.errors.BotCreateLimitExceeded`.

[Schema sources](/reference/telegram/#provenance)
