# payments.getSavedStarGift()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-saved-star-gift/

## Signature

```tl
payments.getSavedStarGift#b455a106 stargift:Vector<InputSavedStarGift> = payments.SavedStarGifts;
```

## Result type

`payments.SavedStarGifts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| stargift | Vector<InputSavedStarGift> | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetSavedStarGift
```

Public access: `miniproto.raw.functions.PaymentsGetSavedStarGift`.

## Result family

[`payments.SavedStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-saved-star-gifts.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`SAVED_ID_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/saved-id-empty.md) | The passed inputSavedStarGiftChat.saved_id is empty. |
| 400 | [`STARGIFT_OWNER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-owner-invalid.md) | You cannot transfer or sell a gift owned by another user. |
| 400 | [`STARGIFT_SLUG_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-slug-invalid.md) | The specified gift slug is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputSavedStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-saved-star-gift.md)
Known selected constructors: [`inputSavedStarGiftChat`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-saved-star-gift-chat.md), [`inputSavedStarGiftSlug`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-saved-star-gift-slug.md), [`inputSavedStarGiftUser`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-saved-star-gift-user.md)

## Returned types

[`payments.SavedStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-saved-star-gifts.md)
Known selected constructors: [`payments.savedStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/saved-star-gifts.md)

## Related methods

[`payments.convertStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/convert-star-gift.md), [`payments.craftStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/craft-star-gift.md), [`payments.createStarGiftCollection()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/create-star-gift-collection.md), [`payments.deleteStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/delete-star-gift.md), [`payments.getCraftStarGifts()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-craft-star-gifts.md), [`payments.getSavedStarGifts()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-saved-star-gifts.md), [`payments.getStarGiftWithdrawalUrl()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-star-gift-withdrawal-url.md), [`payments.saveStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/save-star-gift.md), [`payments.toggleStarGiftsPinnedToTop()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/toggle-star-gifts-pinned-to-top.md), [`payments.transferStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/transfer-star-gift.md), [`payments.updateStarGiftCollection()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/update-star-gift-collection.md), [`payments.updateStarGiftPrice()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/update-star-gift-price.md), [`payments.upgradeStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/upgrade-star-gift.md), [`payments.withdrawStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/withdraw-star-gift.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
