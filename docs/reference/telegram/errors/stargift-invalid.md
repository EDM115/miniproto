---
title: "STARGIFT_INVALID"
description: "The passed gift is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARGIFT_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The passed gift is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.checkCanSendGift()`](/reference/telegram/functions/payments/check-can-send-gift/), [`payments.getCraftStarGifts()`](/reference/telegram/functions/payments/get-craft-star-gifts/), [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.getResaleStarGifts()`](/reference/telegram/functions/payments/get-resale-star-gifts/), [`payments.getStarGiftAuctionAcquiredGifts()`](/reference/telegram/functions/payments/get-star-gift-auction-acquired-gifts/), [`payments.getStarGiftAuctionState()`](/reference/telegram/functions/payments/get-star-gift-auction-state/), [`payments.getStarGiftUpgradeAttributes()`](/reference/telegram/functions/payments/get-star-gift-upgrade-attributes/), [`payments.getStarGiftUpgradePreview()`](/reference/telegram/functions/payments/get-star-gift-upgrade-preview/)

## Python error class

```python
from miniproto.errors import StargiftInvalid
```

Public access: `miniproto.errors.StargiftInvalid`.

[Schema sources](/reference/telegram/#provenance)
