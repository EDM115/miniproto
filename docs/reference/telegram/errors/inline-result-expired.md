---
title: "INLINE_RESULT_EXPIRED"
description: "The inline query expired."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:INLINE_RESULT_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The inline query expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/)

## Python error class

```python
from miniproto.errors import InlineResultExpired
```

Public access: `miniproto.errors.InlineResultExpired`.

[Schema sources](/reference/telegram/#provenance)
