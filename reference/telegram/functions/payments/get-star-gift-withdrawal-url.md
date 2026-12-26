# payments.getStarGiftWithdrawalUrl()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-star-gift-withdrawal-url/

## Signature

```tl
payments.getStarGiftWithdrawalUrl#c8ca817b flags:# stargift:InputSavedStarGift tmp_password:bytes = payments.StarGiftWithdrawalUrl;
```

## Result type

`payments.StarGiftWithdrawalUrl`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| stargift | InputSavedStarGift | — | — |  |
| tmp_password | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetStarGiftWithdrawalUrl
```

Public access: `miniproto.raw.functions.PaymentsGetStarGiftWithdrawalUrl`.

## Result family

[`payments.StarGiftWithdrawalUrl`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-withdrawal-url.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PASSWORD_HASH_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/password-hash-invalid.md) | The provided password hash is invalid. |
| 400 | [`PASSWORD_TOO_FRESH_%d`](https://edm115.github.io/miniproto/reference/telegram/errors/password-too-fresh.md) | The password was modified less than 24 hours ago, try again in %d seconds. |
| 400 | [`SESSION_TOO_FRESH_%d`](https://edm115.github.io/miniproto/reference/telegram/errors/session-too-fresh.md) | This session was created less than 24 hours ago, try again in %d seconds. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputSavedStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-saved-star-gift.md)
Known selected constructors: [`inputSavedStarGiftChat`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-saved-star-gift-chat.md), [`inputSavedStarGiftSlug`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-saved-star-gift-slug.md), [`inputSavedStarGiftUser`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-saved-star-gift-user.md)

## Returned types

[`payments.StarGiftWithdrawalUrl`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-withdrawal-url.md)
Known selected constructors: [`payments.starGiftWithdrawalUrl`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-withdrawal-url.md)

## Related methods

[`payments.convertStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/convert-star-gift.md), [`payments.craftStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/craft-star-gift.md), [`payments.createStarGiftCollection()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/create-star-gift-collection.md), [`payments.deleteStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/delete-star-gift.md), [`payments.getSavedStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-saved-star-gift.md), [`payments.saveStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/save-star-gift.md), [`payments.toggleStarGiftsPinnedToTop()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/toggle-star-gifts-pinned-to-top.md), [`payments.transferStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/transfer-star-gift.md), [`payments.updateStarGiftCollection()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/update-star-gift-collection.md), [`payments.updateStarGiftPrice()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/update-star-gift-price.md), [`payments.upgradeStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/upgrade-star-gift.md), [`payments.withdrawStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/withdraw-star-gift.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
