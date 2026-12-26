---
title: "INPUT_TEXT_TOO_LONG"
description: "The specified text is too long."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:INPUT_TEXT_TOO_LONG"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified text is too long.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.summarizeText()`](/reference/telegram/functions/messages/summarize-text/), [`messages.translateText()`](/reference/telegram/functions/messages/translate-text/)

## Python error class

```python
from miniproto.errors import InputTextTooLong
```

Public access: `miniproto.errors.InputTextTooLong`.

[Schema sources](/reference/telegram/#provenance)
