---
title: "STARGIFT_ALREADY_UPGRADED"
description: "The specified gift was already upgraded to a collectible gift."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARGIFT_ALREADY_UPGRADED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified gift was already upgraded to a collectible gift.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/), [`payments.upgradeStarGift()`](/reference/telegram/functions/payments/upgrade-star-gift/)

## Python error class

```python
from miniproto.errors import StargiftAlreadyUpgraded
```

Public access: `miniproto.errors.StargiftAlreadyUpgraded`.

[Schema sources](/reference/telegram/#provenance)
