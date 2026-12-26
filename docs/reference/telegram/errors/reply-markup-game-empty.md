---
title: "REPLY_MARKUP_GAME_EMPTY"
description: "A game message is being edited, but the newly provided keyboard doesn't have a keyboardButtonGame button."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:REPLY_MARKUP_GAME_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A game message is being edited, but the newly provided keyboard doesn't have a keyboardButtonGame button.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/)

## Python error class

```python
from miniproto.errors import ReplyMarkupGameEmpty
```

Public access: `miniproto.errors.ReplyMarkupGameEmpty`.

[Schema sources](/reference/telegram/#provenance)
