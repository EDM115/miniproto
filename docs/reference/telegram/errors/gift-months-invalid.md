---
title: "GIFT_MONTHS_INVALID"
description: "The value passed in invoice.inputInvoicePremiumGiftStars.months is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:GIFT_MONTHS_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The value passed in invoice.inputInvoicePremiumGiftStars.months is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/)

## Python error class

```python
from miniproto.errors import GiftMonthsInvalid
```

Public access: `miniproto.errors.GiftMonthsInvalid`.

[Schema sources](/reference/telegram/#provenance)
