# payments.getCraftStarGifts()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-craft-star-gifts/

## Signature

```tl
payments.getCraftStarGifts#fd05dd00 gift_id:long offset:string limit:int = payments.SavedStarGifts;
```

## Result type

`payments.SavedStarGifts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| gift_id | long | — | — |  |
| offset | string | — | — |  |
| limit | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetCraftStarGifts
```

Public access: `miniproto.raw.functions.PaymentsGetCraftStarGifts`.

## Result family

[`payments.SavedStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-saved-star-gifts.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`STARGIFT_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-invalid.md) | The passed gift is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.SavedStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-saved-star-gifts.md)
Known selected constructors: [`payments.savedStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/saved-star-gifts.md)

## Related methods

[`payments.getSavedStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-saved-star-gift.md), [`payments.getSavedStarGifts()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-saved-star-gifts.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
