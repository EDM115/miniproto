---
title: "payments.getStarGiftWithdrawalUrl"
description: "Telegram function payments.getStarGiftWithdrawalUrl() returning payments.StarGiftWithdrawalUrl."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.getStarGiftWithdrawalUrl"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc8ca817b"
---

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

[`payments.StarGiftWithdrawalUrl`](/reference/telegram/types/results/payments-star-gift-withdrawal-url/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PASSWORD_HASH_INVALID`](/reference/telegram/errors/password-hash-invalid/) | The provided password hash is invalid. |
| 400 | [`PASSWORD_TOO_FRESH_%d`](/reference/telegram/errors/password-too-fresh/) | The password was modified less than 24 hours ago, try again in %d seconds. |
| 400 | [`SESSION_TOO_FRESH_%d`](/reference/telegram/errors/session-too-fresh/) | This session was created less than 24 hours ago, try again in %d seconds. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputSavedStarGift`](/reference/telegram/types/results/input-saved-star-gift/)
Known selected constructors: [`inputSavedStarGiftChat`](/reference/telegram/types/base/input-saved-star-gift-chat/), [`inputSavedStarGiftSlug`](/reference/telegram/types/base/input-saved-star-gift-slug/), [`inputSavedStarGiftUser`](/reference/telegram/types/base/input-saved-star-gift-user/)

## Returned types

[`payments.StarGiftWithdrawalUrl`](/reference/telegram/types/results/payments-star-gift-withdrawal-url/)
Known selected constructors: [`payments.starGiftWithdrawalUrl`](/reference/telegram/types/payments/star-gift-withdrawal-url/)

## Related methods

[`payments.convertStarGift()`](/reference/telegram/functions/payments/convert-star-gift/), [`payments.craftStarGift()`](/reference/telegram/functions/payments/craft-star-gift/), [`payments.createStarGiftCollection()`](/reference/telegram/functions/payments/create-star-gift-collection/), [`payments.deleteStarGift()`](/reference/telegram/functions/payments/delete-star-gift/), [`payments.getSavedStarGift()`](/reference/telegram/functions/payments/get-saved-star-gift/), [`payments.saveStarGift()`](/reference/telegram/functions/payments/save-star-gift/), [`payments.toggleStarGiftsPinnedToTop()`](/reference/telegram/functions/payments/toggle-star-gifts-pinned-to-top/), [`payments.transferStarGift()`](/reference/telegram/functions/payments/transfer-star-gift/), [`payments.updateStarGiftCollection()`](/reference/telegram/functions/payments/update-star-gift-collection/), [`payments.updateStarGiftPrice()`](/reference/telegram/functions/payments/update-star-gift-price/), [`payments.upgradeStarGift()`](/reference/telegram/functions/payments/upgrade-star-gift/), [`payments.withdrawStarGift()`](/reference/telegram/functions/payments/withdraw-star-gift/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
