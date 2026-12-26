---
title: "STARGIFT_NOT_FOUND"
description: "The specified gift was not found."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARGIFT_NOT_FOUND"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified gift was not found.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/), [`payments.transferStarGift()`](/reference/telegram/functions/payments/transfer-star-gift/), [`payments.updateStarGiftPrice()`](/reference/telegram/functions/payments/update-star-gift-price/)

## Python error class

```python
from miniproto.errors import StargiftNotFound
```

Public access: `miniproto.errors.StargiftNotFound`.

[Schema sources](/reference/telegram/#provenance)
