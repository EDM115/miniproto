---
title: "SEND_MESSAGE_GAME_INVALID"
description: "An inputBotInlineMessageGame can only be contained in an inputBotInlineResultGame, not in an inputBotInlineResult/inputBotInlineResultPhoto/etc."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SEND_MESSAGE_GAME_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

An inputBotInlineMessageGame can only be contained in an inputBotInlineResultGame, not in an inputBotInlineResult/inputBotInlineResultPhoto/etc.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.savePreparedInlineMessage()`](/reference/telegram/functions/messages/save-prepared-inline-message/)

## Python error class

```python
from miniproto.errors import SendMessageGameInvalid
```

Public access: `miniproto.errors.SendMessageGameInvalid`.

[Schema sources](/reference/telegram/#provenance)
