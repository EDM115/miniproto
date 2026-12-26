---
title: "GIFT_STARS_INVALID"
description: "The specified amount of stars is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:GIFT_STARS_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified amount of stars is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/)

## Python error class

```python
from miniproto.errors import GiftStarsInvalid
```

Public access: `miniproto.errors.GiftStarsInvalid`.

[Schema sources](/reference/telegram/#provenance)
