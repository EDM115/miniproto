---
title: "TRANSLATE_REQ_QUOTA_EXCEEDED"
description: "Translation is currently unavailable due to a temporary server-side lack of resources."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TRANSLATE_REQ_QUOTA_EXCEEDED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Translation is currently unavailable due to a temporary server-side lack of resources.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.translateText()`](/reference/telegram/functions/messages/translate-text/)

## Python error class

```python
from miniproto.errors import TranslateReqQuotaExceeded
```

Public access: `miniproto.errors.TranslateReqQuotaExceeded`.

[Schema sources](/reference/telegram/#provenance)
