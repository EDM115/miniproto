# USER_GIFT_UNAVAILABLE

Source: https://edm115.github.io/miniproto/reference/telegram/errors/user-gift-unavailable/

Gifts are not available in the current region ([stars_gifts_enabled](https://core.telegram.org/api/config#stars-gifts-enabled) is equal to false).

## Error details

- code: 400
- parameterized: no
- mapped methods: `payments.canPurchasePremium` (unavailable in this API snapshot), [`payments.getStarsGiftOptions()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-gift-options.md)

## Python error class

```python
from miniproto.errors import UserGiftUnavailable
```

Public access: `miniproto.errors.UserGiftUnavailable`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
