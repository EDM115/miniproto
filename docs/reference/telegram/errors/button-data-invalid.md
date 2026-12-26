---
title: "BUTTON_DATA_INVALID"
description: "The data of one or more of the buttons you provided is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BUTTON_DATA_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The data of one or more of the buttons you provided is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editInlineBotMessage()`](/reference/telegram/functions/messages/edit-inline-bot-message/), [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/)

## Python error class

```python
from miniproto.errors import ButtonDataInvalid
```

Public access: `miniproto.errors.ButtonDataInvalid`.

[Schema sources](/reference/telegram/#provenance)
