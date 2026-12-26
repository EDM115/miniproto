---
title: "payments.getResaleStarGiftsMerged"
description: "Telegram function payments.getResaleStarGiftsMerged() returning payments.ResaleStarGifts."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.getResaleStarGiftsMerged"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x6d2df2ad"
---

## Signature

```tl
payments.getResaleStarGiftsMerged#6d2df2ad flags:# sort_by_price:flags.1?true sort_by_num:flags.2?true sort_desc:flags.4?true stars_only:flags.5?true ton_only:flags.6?true attributes_hash:flags.0?long gift_ids:Vector<long> attributes:flags.3?Vector<StarGiftAttributeId> query:flags.7?string offset:string limit:int = payments.ResaleStarGifts;
```

## Result type

`payments.ResaleStarGifts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| sort_by_price | flags.1?true | flags.1 | — |  |
| sort_by_num | flags.2?true | flags.2 | — |  |
| sort_desc | flags.4?true | flags.4 | — |  |
| stars_only | flags.5?true | flags.5 | — |  |
| ton_only | flags.6?true | flags.6 | — |  |
| attributes_hash | flags.0?long | flags.0 | — |  |
| gift_ids | Vector<long> | — | — |  |
| attributes | flags.3?Vector<StarGiftAttributeId> | flags.3 | — |  |
| query | flags.7?string | flags.7 | — |  |
| offset | string | — | — |  |
| limit | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| sort_by_price | 1 | Controlled by `flags`; present when this bit is set. |
| sort_by_num | 2 | Controlled by `flags`; present when this bit is set. |
| sort_desc | 4 | Controlled by `flags`; present when this bit is set. |
| stars_only | 5 | Controlled by `flags`; present when this bit is set. |
| ton_only | 6 | Controlled by `flags`; present when this bit is set. |
| attributes_hash | 0 | Controlled by `flags`; present when this bit is set. |
| attributes | 3 | Controlled by `flags`; present when this bit is set. |
| query | 7 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetResaleStarGiftsMerged
```

Public access: `miniproto.raw.functions.PaymentsGetResaleStarGiftsMerged`.

## Result family

[`payments.ResaleStarGifts`](/reference/telegram/types/results/payments-resale-star-gifts/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`StarGiftAttributeId`](/reference/telegram/types/results/star-gift-attribute-id/)
Known selected constructors: [`starGiftAttributeIdBackdrop`](/reference/telegram/types/base/star-gift-attribute-id-backdrop/), [`starGiftAttributeIdModel`](/reference/telegram/types/base/star-gift-attribute-id-model/), [`starGiftAttributeIdPattern`](/reference/telegram/types/base/star-gift-attribute-id-pattern/)

## Returned types

[`payments.ResaleStarGifts`](/reference/telegram/types/results/payments-resale-star-gifts/)
Known selected constructors: [`payments.resaleStarGifts`](/reference/telegram/types/payments/resale-star-gifts/)

## Related methods

[`payments.getResaleStarGifts()`](/reference/telegram/functions/payments/get-resale-star-gifts/)

[Schema sources](/reference/telegram/#provenance)
