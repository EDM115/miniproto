---
title: "payments.getStarGiftUpgradePreview"
description: "Telegram function payments.getStarGiftUpgradePreview() returning payments.StarGiftUpgradePreview."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.getStarGiftUpgradePreview"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9c9abcb1"
---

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

[`payments.StarGiftUpgradePreview`](/reference/telegram/types/results/payments-star-gift-upgrade-preview/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`STARGIFT_INVALID`](/reference/telegram/errors/stargift-invalid/) | The passed gift is invalid. |
| 400 | [`STARGIFT_UPGRADE_UNAVAILABLE`](/reference/telegram/errors/stargift-upgrade-unavailable/) | A received gift can only be upgraded to a collectible gift if the [messageActionStarGift](https://core.telegram.org/constructor/messageActionStarGift)/[savedStarGift](https://core.telegram.org/constructor/savedStarGift).`can_upgrade` flag is set. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.StarGiftUpgradePreview`](/reference/telegram/types/results/payments-star-gift-upgrade-preview/)
Known selected constructors: [`payments.starGiftUpgradePreview`](/reference/telegram/types/payments/star-gift-upgrade-preview/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
