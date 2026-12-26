---
title: "STARGIFT_OWNER_INVALID"
description: "You cannot transfer or sell a gift owned by another user."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARGIFT_OWNER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You cannot transfer or sell a gift owned by another user.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.getSavedStarGift()`](/reference/telegram/functions/payments/get-saved-star-gift/), [`payments.saveStarGift()`](/reference/telegram/functions/payments/save-star-gift/), [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/), [`payments.transferStarGift()`](/reference/telegram/functions/payments/transfer-star-gift/)

## Python error class

```python
from miniproto.errors import StargiftOwnerInvalid
```

Public access: `miniproto.errors.StargiftOwnerInvalid`.

[Schema sources](/reference/telegram/#provenance)
