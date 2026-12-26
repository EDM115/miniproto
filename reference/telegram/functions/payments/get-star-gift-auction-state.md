# payments.getStarGiftAuctionState()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-star-gift-auction-state/

## Signature

```tl
payments.getStarGiftAuctionState#5c9ff4d6 auction:InputStarGiftAuction version:int = payments.StarGiftAuctionState;
```

## Result type

`payments.StarGiftAuctionState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| auction | InputStarGiftAuction | — | — |  |
| version | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetStarGiftAuctionState
```

Public access: `miniproto.raw.functions.PaymentsGetStarGiftAuctionState`.

## Result family

[`payments.StarGiftAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-auction-state.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`STARGIFT_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-invalid.md) | The passed gift is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputStarGiftAuction`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-star-gift-auction.md)
Known selected constructors: [`inputStarGiftAuction`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-star-gift-auction.md), [`inputStarGiftAuctionSlug`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-star-gift-auction-slug.md)

## Returned types

[`payments.StarGiftAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-auction-state.md)
Known selected constructors: [`payments.starGiftAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-auction-state.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
