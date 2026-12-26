# PAYMENT_REQUIRED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/payment-required/

Payment is required for this action, see [here &raquo;](https://core.telegram.org/api/gifts) for more info.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.transferStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/transfer-star-gift.md), [`payments.upgradeStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/upgrade-star-gift.md)

## Python error class

```python
from miniproto.errors import PaymentRequired
```

Public access: `miniproto.errors.PaymentRequired`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
