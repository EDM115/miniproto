---
title: "starsTonAmount"
description: "Telegram type starsTonAmount returning StarsAmount."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starsTonAmount"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x74aee3e0"
---

## Signature

```tl
starsTonAmount#74aee3e0 amount:long = StarsAmount;
```

## Result type

`StarsAmount`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| amount | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import StarsTonAmount
```

Public access: `miniproto.raw.types.StarsTonAmount`.

## Result family

[`StarsAmount`](/reference/telegram/types/results/stars-amount/)

## Relationships

- Result family: [`StarsAmount`](/reference/telegram/types/results/stars-amount/)
- Related constructors: [`starsAmount`](/reference/telegram/types/base/stars-amount/)
- Accepted by: [`payments.sendStarGiftOffer()`](/reference/telegram/functions/payments/send-star-gift-offer/), [`payments.updateStarGiftPrice()`](/reference/telegram/functions/payments/update-star-gift-price/), [`messageActionStarGiftPurchaseOffer`](/reference/telegram/types/base/message-action-star-gift-purchase-offer/), [`messageActionStarGiftPurchaseOfferDeclined`](/reference/telegram/types/base/message-action-star-gift-purchase-offer-declined/), [`messageActionStarGiftUnique`](/reference/telegram/types/base/message-action-star-gift-unique/), [`messageActionSuggestedPostApproval`](/reference/telegram/types/base/message-action-suggested-post-approval/), [`messageActionSuggestedPostSuccess`](/reference/telegram/types/base/message-action-suggested-post-success/), [`payments.starsStatus`](/reference/telegram/types/payments/stars-status/), [`starGiftUnique`](/reference/telegram/types/base/star-gift-unique/), [`starRefProgram`](/reference/telegram/types/base/star-ref-program/), [`starsRevenueStatus`](/reference/telegram/types/base/stars-revenue-status/), [`starsTransaction`](/reference/telegram/types/base/stars-transaction/), [`suggestedPost`](/reference/telegram/types/base/suggested-post/), [`updateStarsBalance`](/reference/telegram/types/base/update-stars-balance/)

[Schema sources](/reference/telegram/#provenance)
