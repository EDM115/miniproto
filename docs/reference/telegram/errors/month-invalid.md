---
title: "MONTH_INVALID"
description: "The number of months specified in inputInvoicePremiumGiftStars.months is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MONTH_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The number of months specified in inputInvoicePremiumGiftStars.months is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/)

## Python error class

```python
from miniproto.errors import MonthInvalid
```

Public access: `miniproto.errors.MonthInvalid`.

[Schema sources](/reference/telegram/#provenance)
