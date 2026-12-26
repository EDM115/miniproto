---
title: "payments.getSavedStarGift"
description: "Telegram function payments.getSavedStarGift() returning payments.SavedStarGifts."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.getSavedStarGift"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb455a106"
---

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

[`payments.SavedStarGifts`](/reference/telegram/types/results/payments-saved-star-gifts/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`SAVED_ID_EMPTY`](/reference/telegram/errors/saved-id-empty/) | The passed inputSavedStarGiftChat.saved_id is empty. |
| 400 | [`STARGIFT_OWNER_INVALID`](/reference/telegram/errors/stargift-owner-invalid/) | You cannot transfer or sell a gift owned by another user. |
| 400 | [`STARGIFT_SLUG_INVALID`](/reference/telegram/errors/stargift-slug-invalid/) | The specified gift slug is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputSavedStarGift`](/reference/telegram/types/results/input-saved-star-gift/)
Known selected constructors: [`inputSavedStarGiftChat`](/reference/telegram/types/base/input-saved-star-gift-chat/), [`inputSavedStarGiftSlug`](/reference/telegram/types/base/input-saved-star-gift-slug/), [`inputSavedStarGiftUser`](/reference/telegram/types/base/input-saved-star-gift-user/)

## Returned types

[`payments.SavedStarGifts`](/reference/telegram/types/results/payments-saved-star-gifts/)
Known selected constructors: [`payments.savedStarGifts`](/reference/telegram/types/payments/saved-star-gifts/)

## Related methods

[`payments.convertStarGift()`](/reference/telegram/functions/payments/convert-star-gift/), [`payments.craftStarGift()`](/reference/telegram/functions/payments/craft-star-gift/), [`payments.createStarGiftCollection()`](/reference/telegram/functions/payments/create-star-gift-collection/), [`payments.deleteStarGift()`](/reference/telegram/functions/payments/delete-star-gift/), [`payments.getCraftStarGifts()`](/reference/telegram/functions/payments/get-craft-star-gifts/), [`payments.getSavedStarGifts()`](/reference/telegram/functions/payments/get-saved-star-gifts/), [`payments.getStarGiftWithdrawalUrl()`](/reference/telegram/functions/payments/get-star-gift-withdrawal-url/), [`payments.saveStarGift()`](/reference/telegram/functions/payments/save-star-gift/), [`payments.toggleStarGiftsPinnedToTop()`](/reference/telegram/functions/payments/toggle-star-gifts-pinned-to-top/), [`payments.transferStarGift()`](/reference/telegram/functions/payments/transfer-star-gift/), [`payments.updateStarGiftCollection()`](/reference/telegram/functions/payments/update-star-gift-collection/), [`payments.updateStarGiftPrice()`](/reference/telegram/functions/payments/update-star-gift-price/), [`payments.upgradeStarGift()`](/reference/telegram/functions/payments/upgrade-star-gift/), [`payments.withdrawStarGift()`](/reference/telegram/functions/payments/withdraw-star-gift/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
