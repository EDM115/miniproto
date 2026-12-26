---
title: "TRANSLATION_TIMEOUT"
description: "A timeout occurred while translating the specified text."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "500:TRANSLATION_TIMEOUT"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A timeout occurred while translating the specified text.

## Error details

- code: 500
- parameterized: no
- mapped methods: [`messages.translateText()`](/reference/telegram/functions/messages/translate-text/)

## Python error class

```python
from miniproto.errors import TranslationTimeout
```

Public access: `miniproto.errors.TranslationTimeout`.

[Schema sources](/reference/telegram/#provenance)
