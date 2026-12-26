---
title: "payments.getCraftStarGifts"
description: "Telegram function payments.getCraftStarGifts() returning payments.SavedStarGifts."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.getCraftStarGifts"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xfd05dd00"
---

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

[`payments.SavedStarGifts`](/reference/telegram/types/results/payments-saved-star-gifts/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`STARGIFT_INVALID`](/reference/telegram/errors/stargift-invalid/) | The passed gift is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.SavedStarGifts`](/reference/telegram/types/results/payments-saved-star-gifts/)
Known selected constructors: [`payments.savedStarGifts`](/reference/telegram/types/payments/saved-star-gifts/)

## Related methods

[`payments.getSavedStarGift()`](/reference/telegram/functions/payments/get-saved-star-gift/), [`payments.getSavedStarGifts()`](/reference/telegram/functions/payments/get-saved-star-gifts/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
