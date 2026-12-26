---
title: "PURPOSE_INVALID"
description: "The specified payment purpose is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PURPOSE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified payment purpose is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/)

## Python error class

```python
from miniproto.errors import PurposeInvalid
```

Public access: `miniproto.errors.PurposeInvalid`.

[Schema sources](/reference/telegram/#provenance)
