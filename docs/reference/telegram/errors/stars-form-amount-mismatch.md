---
title: "STARS_FORM_AMOUNT_MISMATCH"
description: "The form amount has changed, please fetch the new form using [payments.getPaymentForm](https://core.telegram.org/method/payments.getPaymentForm) and restart the process."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:STARS_FORM_AMOUNT_MISMATCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The form amount has changed, please fetch the new form using [payments.getPaymentForm](https://core.telegram.org/method/payments.getPaymentForm) and restart the process.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/)

## Python error class

```python
from miniproto.errors import StarsFormAmountMismatch
```

Public access: `miniproto.errors.StarsFormAmountMismatch`.

[Schema sources](/reference/telegram/#provenance)
