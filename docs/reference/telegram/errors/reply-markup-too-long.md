---
title: "REPLY_MARKUP_TOO_LONG"
description: "The specified reply_markup is too long."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:REPLY_MARKUP_TOO_LONG"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified reply_markup is too long.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/)

## Python error class

```python
from miniproto.errors import ReplyMarkupTooLong
```

Public access: `miniproto.errors.ReplyMarkupTooLong`.

[Schema sources](/reference/telegram/#provenance)
