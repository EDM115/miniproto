---
title: "LANG_CODE_INVALID"
description: "The specified language code is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:LANG_CODE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified language code is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`bots.getBotInfo()`](/reference/telegram/functions/bots/get-bot-info/), [`bots.resetBotCommands()`](/reference/telegram/functions/bots/reset-bot-commands/), [`bots.setBotCommands()`](/reference/telegram/functions/bots/set-bot-commands/)

## Python error class

```python
from miniproto.errors import LangCodeInvalid
```

Public access: `miniproto.errors.LangCodeInvalid`.

[Schema sources](/reference/telegram/#provenance)
