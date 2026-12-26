---
title: "STARGIFT_UPGRADE_UNAVAILABLE"
description: "A received gift can only be upgraded to a collectible gift if the [messageActionStarGift](https://core.telegram.org/constructor/messageActionStarGift)/[savedStarGift](https://core.telegram.org/constructor/savedStarGift).`can_upgrade` flag is set."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARGIFT_UPGRADE_UNAVAILABLE"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A received gift can only be upgraded to a collectible gift if the [messageActionStarGift](https://core.telegram.org/constructor/messageActionStarGift)/[savedStarGift](https://core.telegram.org/constructor/savedStarGift).`can_upgrade` flag is set.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.getStarGiftUpgradePreview()`](/reference/telegram/functions/payments/get-star-gift-upgrade-preview/), [`payments.upgradeStarGift()`](/reference/telegram/functions/payments/upgrade-star-gift/)

## Python error class

```python
from miniproto.errors import StargiftUpgradeUnavailable
```

Public access: `miniproto.errors.StargiftUpgradeUnavailable`.

[Schema sources](/reference/telegram/#provenance)
