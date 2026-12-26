# payments.getStarGiftUpgradePreview()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-star-gift-upgrade-preview/

## Signature

```tl
payments.getStarGiftUpgradePreview#9c9abcb1 gift_id:long = payments.StarGiftUpgradePreview;
```

## Result type

`payments.StarGiftUpgradePreview`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| gift_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetStarGiftUpgradePreview
```

Public access: `miniproto.raw.functions.PaymentsGetStarGiftUpgradePreview`.

## Result family

[`payments.StarGiftUpgradePreview`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-upgrade-preview.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`STARGIFT_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-invalid.md) | The passed gift is invalid. |
| 400 | [`STARGIFT_UPGRADE_UNAVAILABLE`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-upgrade-unavailable.md) | A received gift can only be upgraded to a collectible gift if the [messageActionStarGift](https://core.telegram.org/constructor/messageActionStarGift)/[savedStarGift](https://core.telegram.org/constructor/savedStarGift).`can_upgrade` flag is set. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.StarGiftUpgradePreview`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-upgrade-preview.md)
Known selected constructors: [`payments.starGiftUpgradePreview`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-upgrade-preview.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
