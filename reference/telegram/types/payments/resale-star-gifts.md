# payments.resaleStarGifts

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/resale-star-gifts/

## Signature

```tl
payments.resaleStarGifts#947a12df flags:# count:int gifts:Vector<StarGift> next_offset:flags.0?string attributes:flags.1?Vector<StarGiftAttribute> attributes_hash:flags.1?long chats:Vector<Chat> counters:flags.2?Vector<StarGiftAttributeCounter> users:Vector<User> = payments.ResaleStarGifts;
```

## Result type

`payments.ResaleStarGifts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| gifts | Vector<StarGift> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |
| attributes | flags.1?Vector<StarGiftAttribute> | flags.1 | — |  |
| attributes_hash | flags.1?long | flags.1 | — |  |
| chats | Vector<Chat> | — | — |  |
| counters | flags.2?Vector<StarGiftAttributeCounter> | flags.2 | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |
| attributes | 1 | Controlled by `flags`; present when this bit is set. |
| attributes_hash | 1 | Controlled by `flags`; present when this bit is set. |
| counters | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsResaleStarGifts
```

Public access: `miniproto.raw.types.PaymentsResaleStarGifts`.

## Result family

[`payments.ResaleStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-resale-star-gifts.md)

## Relationships

- Result family: [`payments.ResaleStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-resale-star-gifts.md)
- Returned by: [`payments.getResaleStarGifts()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-resale-star-gifts.md), [`payments.getResaleStarGiftsMerged()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-resale-star-gifts-merged.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
