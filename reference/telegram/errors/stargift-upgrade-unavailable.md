# STARGIFT_UPGRADE_UNAVAILABLE

Source: https://edm115.github.io/miniproto/reference/telegram/errors/stargift-upgrade-unavailable/

A received gift can only be upgraded to a collectible gift if the [messageActionStarGift](https://core.telegram.org/constructor/messageActionStarGift)/[savedStarGift](https://core.telegram.org/constructor/savedStarGift).`can_upgrade` flag is set.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-form.md), [`payments.getStarGiftUpgradePreview()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-star-gift-upgrade-preview.md), [`payments.upgradeStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/upgrade-star-gift.md)

## Python error class

```python
from miniproto.errors import StargiftUpgradeUnavailable
```

Public access: `miniproto.errors.StargiftUpgradeUnavailable`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
