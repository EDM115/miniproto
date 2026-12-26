---
title: "INVOICE_INVALID"
description: "The specified invoice is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:INVOICE_INVALID"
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
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.sendPaymentForm()`](/reference/telegram/functions/payments/send-payment-form/), [`payments.sendStarGiftOffer()`](/reference/telegram/functions/payments/send-star-gift-offer/)

## Python error class

```python
from miniproto.errors import InvoiceInvalid
```

Public access: `miniproto.errors.InvoiceInvalid`.

[Schema sources](/reference/telegram/#provenance)
