---
title: "Timeout"
description: "Timeout while fetching data."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "-503:Timeout"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Timeout while fetching data.

## Error details

- code: -503
- parameterized: no
- mapped methods: [`messages.getBotCallbackAnswer()`](/reference/telegram/functions/messages/get-bot-callback-answer/), [`messages.getInlineBotResults()`](/reference/telegram/functions/messages/get-inline-bot-results/)

## Python error class

```python
from miniproto.errors import Timeout
```

Public access: `miniproto.errors.Timeout`.

[Schema sources](/reference/telegram/#provenance)
