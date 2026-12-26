---
title: "RESULT_ID_DUPLICATE"
description: "You provided a duplicate result ID."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:RESULT_ID_DUPLICATE"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You provided a duplicate result ID.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/)

## Python error class

```python
from miniproto.errors import ResultIdDuplicate
```

Public access: `miniproto.errors.ResultIdDuplicate`.

[Schema sources](/reference/telegram/#provenance)
