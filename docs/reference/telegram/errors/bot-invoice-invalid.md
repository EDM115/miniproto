---
title: "BOT_INVOICE_INVALID"
description: "The specified invoice is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOT_INVOICE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified invoice is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/)

## Python error class

```python
from miniproto.errors import BotInvoiceInvalid
```

Public access: `miniproto.errors.BotInvoiceInvalid`.

[Schema sources](/reference/telegram/#provenance)
