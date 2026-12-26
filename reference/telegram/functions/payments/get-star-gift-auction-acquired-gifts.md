# payments.getStarGiftAuctionAcquiredGifts()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-star-gift-auction-acquired-gifts/

## Signature

```tl
payments.getStarGiftAuctionAcquiredGifts#6ba2cbec gift_id:long = payments.StarGiftAuctionAcquiredGifts;
```

## Result type

`payments.StarGiftAuctionAcquiredGifts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| gift_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetStarGiftAuctionAcquiredGifts
```

Public access: `miniproto.raw.functions.PaymentsGetStarGiftAuctionAcquiredGifts`.

## Result family

[`payments.StarGiftAuctionAcquiredGifts`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-auction-acquired-gifts.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`STARGIFT_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-invalid.md) | The passed gift is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.StarGiftAuctionAcquiredGifts`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-auction-acquired-gifts.md)
Known selected constructors: [`payments.starGiftAuctionAcquiredGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-auction-acquired-gifts.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
