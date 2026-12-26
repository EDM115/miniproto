# payments.getStarGiftActiveAuctions()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-star-gift-active-auctions/

## Signature

```tl
payments.getStarGiftActiveAuctions#a5d0514d hash:long = payments.StarGiftActiveAuctions;
```

## Result type

`payments.StarGiftActiveAuctions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetStarGiftActiveAuctions
```

Public access: `miniproto.raw.functions.PaymentsGetStarGiftActiveAuctions`.

## Result family

[`payments.StarGiftActiveAuctions`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-active-auctions.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.StarGiftActiveAuctions`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-active-auctions.md)
Known selected constructors: [`payments.starGiftActiveAuctions`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-active-auctions.md), [`payments.starGiftActiveAuctionsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-active-auctions-not-modified.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
