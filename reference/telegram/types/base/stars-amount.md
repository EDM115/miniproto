# starsAmount

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/stars-amount/

## Signature

```tl
starsAmount#bbb6b4a3 amount:long nanos:int = StarsAmount;
```

## Result type

`StarsAmount`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| amount | long | — | — |  |
| nanos | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import StarsAmount
```

Public access: `miniproto.raw.types.StarsAmount`.

## Result family

[`StarsAmount`](https://edm115.github.io/miniproto/reference/telegram/types/results/stars-amount.md)

## Relationships

- Result family: [`StarsAmount`](https://edm115.github.io/miniproto/reference/telegram/types/results/stars-amount.md)
- Related constructors: [`starsTonAmount`](https://edm115.github.io/miniproto/reference/telegram/types/base/stars-ton-amount.md)
- Accepted by: [`payments.sendStarGiftOffer()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-star-gift-offer.md), [`payments.updateStarGiftPrice()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/update-star-gift-price.md), [`messageActionStarGiftPurchaseOffer`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-star-gift-purchase-offer.md), [`messageActionStarGiftPurchaseOfferDeclined`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-star-gift-purchase-offer-declined.md), [`messageActionStarGiftUnique`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-star-gift-unique.md), [`messageActionSuggestedPostApproval`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-suggested-post-approval.md), [`messageActionSuggestedPostSuccess`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-suggested-post-success.md), [`payments.starsStatus`](https://edm115.github.io/miniproto/reference/telegram/types/payments/stars-status.md), [`starGiftUnique`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-unique.md), [`starRefProgram`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-ref-program.md), [`starsRevenueStatus`](https://edm115.github.io/miniproto/reference/telegram/types/base/stars-revenue-status.md), [`starsTransaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/stars-transaction.md), [`suggestedPost`](https://edm115.github.io/miniproto/reference/telegram/types/base/suggested-post.md), [`updateStarsBalance`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-stars-balance.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
