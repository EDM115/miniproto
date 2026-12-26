---
title: "BUTTON_URL_INVALID"
description: "Button URL invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BUTTON_URL_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Button URL invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`bots.setBotMenuButton()`](/reference/telegram/functions/bots/set-bot-menu-button/), [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/)

## Python error class

```python
from miniproto.errors import ButtonUrlInvalid
```

Public access: `miniproto.errors.ButtonUrlInvalid`.

[Schema sources](/reference/telegram/#provenance)
