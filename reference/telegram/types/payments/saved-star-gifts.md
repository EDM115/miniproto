# payments.savedStarGifts

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/saved-star-gifts/

## Signature

```tl
payments.savedStarGifts#95f389b1 flags:# count:int chat_notifications_enabled:flags.1?Bool gifts:Vector<SavedStarGift> next_offset:flags.0?string chats:Vector<Chat> users:Vector<User> = payments.SavedStarGifts;
```

## Result type

`payments.SavedStarGifts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| chat_notifications_enabled | flags.1?Bool | flags.1 | — |  |
| gifts | Vector<SavedStarGift> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| chat_notifications_enabled | 1 | Controlled by `flags`; present when this bit is set. |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsSavedStarGifts
```

Public access: `miniproto.raw.types.PaymentsSavedStarGifts`.

## Result family

[`payments.SavedStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-saved-star-gifts.md)

## Relationships

- Result family: [`payments.SavedStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-saved-star-gifts.md)
- Returned by: [`payments.getCraftStarGifts()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-craft-star-gifts.md), [`payments.getSavedStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-saved-star-gift.md), [`payments.getSavedStarGifts()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-saved-star-gifts.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
