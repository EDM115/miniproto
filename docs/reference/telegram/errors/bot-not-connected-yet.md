---
title: "BOT_NOT_CONNECTED_YET"
description: "No [business bot](https://core.telegram.org/api/business#connected-bots) is connected to the currently logged in user."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOT_NOT_CONNECTED_YET"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

No [business bot](https://core.telegram.org/api/business#connected-bots) is connected to the currently logged in user.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.disablePeerConnectedBot()`](/reference/telegram/functions/account/disable-peer-connected-bot/)

## Python error class

```python
from miniproto.errors import BotNotConnectedYet
```

Public access: `miniproto.errors.BotNotConnectedYet`.

[Schema sources](/reference/telegram/#provenance)
