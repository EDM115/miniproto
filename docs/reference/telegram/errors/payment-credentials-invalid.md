---
title: "PAYMENT_CREDENTIALS_INVALID"
description: "The specified payment credentials are invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PAYMENT_CREDENTIALS_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified payment credentials are invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.sendPaymentForm()`](/reference/telegram/functions/payments/send-payment-form/)

## Python error class

```python
from miniproto.errors import PaymentCredentialsInvalid
```

Public access: `miniproto.errors.PaymentCredentialsInvalid`.

[Schema sources](/reference/telegram/#provenance)
