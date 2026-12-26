---
title: "NO_PAYMENT_NEEDED"
description: "The upgrade/transfer of the specified gift was already paid for or is free."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:NO_PAYMENT_NEEDED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The upgrade/transfer of the specified gift was already paid for or is free.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/)

## Python error class

```python
from miniproto.errors import NoPaymentNeeded
```

Public access: `miniproto.errors.NoPaymentNeeded`.

[Schema sources](/reference/telegram/#provenance)
