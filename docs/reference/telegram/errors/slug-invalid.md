---
title: "SLUG_INVALID"
description: "The specified invoice slug is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SLUG_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified invoice slug is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/)

## Python error class

```python
from miniproto.errors import SlugInvalid
```

Public access: `miniproto.errors.SlugInvalid`.

[Schema sources](/reference/telegram/#provenance)
