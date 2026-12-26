---
title: "STARGIFT_ALREADY_REFUNDED"
description: "The specified star gift was already refunded."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARGIFT_ALREADY_REFUNDED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified star gift was already refunded.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/)

## Python error class

```python
from miniproto.errors import StargiftAlreadyRefunded
```

Public access: `miniproto.errors.StargiftAlreadyRefunded`.

[Schema sources](/reference/telegram/#provenance)
