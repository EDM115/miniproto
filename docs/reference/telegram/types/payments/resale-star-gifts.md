---
title: "payments.resaleStarGifts"
description: "Telegram type payments.resaleStarGifts returning payments.ResaleStarGifts."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.resaleStarGifts"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x947a12df"
---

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

[`payments.ResaleStarGifts`](/reference/telegram/types/results/payments-resale-star-gifts/)

## Relationships

- Result family: [`payments.ResaleStarGifts`](/reference/telegram/types/results/payments-resale-star-gifts/)
- Returned by: [`payments.getResaleStarGifts()`](/reference/telegram/functions/payments/get-resale-star-gifts/), [`payments.getResaleStarGiftsMerged()`](/reference/telegram/functions/payments/get-resale-star-gifts-merged/)

[Schema sources](/reference/telegram/#provenance)
