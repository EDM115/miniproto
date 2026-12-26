---
title: "BUTTON_TYPE_INVALID"
description: "The type of one or more of the buttons you provided is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BUTTON_TYPE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The type of one or more of the buttons you provided is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/)

## Python error class

```python
from miniproto.errors import ButtonTypeInvalid
```

Public access: `miniproto.errors.ButtonTypeInvalid`.

[Schema sources](/reference/telegram/#provenance)
