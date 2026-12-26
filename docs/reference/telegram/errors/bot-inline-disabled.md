---
title: "BOT_INLINE_DISABLED"
description: "This bot can't be used in inline mode."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOT_INLINE_DISABLED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This bot can't be used in inline mode.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getInlineBotResults()`](/reference/telegram/functions/messages/get-inline-bot-results/)

## Python error class

```python
from miniproto.errors import BotInlineDisabled
```

Public access: `miniproto.errors.BotInlineDisabled`.

[Schema sources](/reference/telegram/#provenance)
