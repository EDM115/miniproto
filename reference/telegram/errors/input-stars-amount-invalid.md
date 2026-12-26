# INPUT_STARS_AMOUNT_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/input-stars-amount-invalid/

The specified offer amount in stars is invalid, see [here &raquo;](https://core.telegram.org/api/gifts#collectible-gift-purchase-offers) for the allowed range.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.sendStarGiftOffer()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-star-gift-offer.md)

## Python error class

```python
from miniproto.errors import InputStarsAmountInvalid
```

Public access: `miniproto.errors.InputStarsAmountInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
