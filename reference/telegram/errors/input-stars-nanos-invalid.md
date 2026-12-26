# INPUT_STARS_NANOS_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/input-stars-nanos-invalid/

The specified offer amount in nanotons is invalid, see [here &raquo;](https://core.telegram.org/api/gifts#collectible-gift-purchase-offers) for the allowed range.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.sendStarGiftOffer()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-star-gift-offer.md)

## Python error class

```python
from miniproto.errors import InputStarsNanosInvalid
```

Public access: `miniproto.errors.InputStarsNanosInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
