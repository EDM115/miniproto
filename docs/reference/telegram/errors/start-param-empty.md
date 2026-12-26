---
title: "START_PARAM_EMPTY"
description: "The start parameter is empty."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:START_PARAM_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The start parameter is empty.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/), [`messages.startBot()`](/reference/telegram/functions/messages/start-bot/)

## Python error class

```python
from miniproto.errors import StartParamEmpty
```

Public access: `miniproto.errors.StartParamEmpty`.

[Schema sources](/reference/telegram/#provenance)
