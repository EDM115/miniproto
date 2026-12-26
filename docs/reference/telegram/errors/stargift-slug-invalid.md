---
title: "STARGIFT_SLUG_INVALID"
description: "The specified gift slug is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARGIFT_SLUG_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified gift slug is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.getSavedStarGift()`](/reference/telegram/functions/payments/get-saved-star-gift/), [`payments.getUniqueStarGift()`](/reference/telegram/functions/payments/get-unique-star-gift/), [`payments.getUniqueStarGiftValueInfo()`](/reference/telegram/functions/payments/get-unique-star-gift-value-info/), [`payments.sendStarGiftOffer()`](/reference/telegram/functions/payments/send-star-gift-offer/), [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/)

## Python error class

```python
from miniproto.errors import StargiftSlugInvalid
```

Public access: `miniproto.errors.StargiftSlugInvalid`.

[Schema sources](/reference/telegram/#provenance)
