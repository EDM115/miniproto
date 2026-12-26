---
title: "RESULT_ID_INVALID"
description: "One of the specified result IDs is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:RESULT_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

One of the specified result IDs is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.savePreparedInlineMessage()`](/reference/telegram/functions/messages/save-prepared-inline-message/), [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/), [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/)

## Python error class

```python
from miniproto.errors import ResultIdInvalid
```

Public access: `miniproto.errors.ResultIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
