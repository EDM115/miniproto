---
title: "BOT_ALREADY_DISABLED"
description: "The connected business bot was already disabled for the specified peer."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOT_ALREADY_DISABLED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The connected business bot was already disabled for the specified peer.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.disablePeerConnectedBot()`](/reference/telegram/functions/account/disable-peer-connected-bot/)

## Python error class

```python
from miniproto.errors import BotAlreadyDisabled
```

Public access: `miniproto.errors.BotAlreadyDisabled`.

[Schema sources](/reference/telegram/#provenance)
