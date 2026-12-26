# STARGIFT_OWNER_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/stargift-owner-invalid/

You cannot transfer or sell a gift owned by another user.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-form.md), [`payments.getSavedStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-saved-star-gift.md), [`payments.saveStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/save-star-gift.md), [`payments.sendStarsForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-stars-form.md), [`payments.transferStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/transfer-star-gift.md)

## Python error class

```python
from miniproto.errors import StargiftOwnerInvalid
```

Public access: `miniproto.errors.StargiftOwnerInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
