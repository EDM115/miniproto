---
title: "NEXT_OFFSET_INVALID"
description: "The specified offset is longer than 64 bytes."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:NEXT_OFFSET_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified offset is longer than 64 bytes.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/)

## Python error class

```python
from miniproto.errors import NextOffsetInvalid
```

Public access: `miniproto.errors.NextOffsetInvalid`.

[Schema sources](/reference/telegram/#provenance)
