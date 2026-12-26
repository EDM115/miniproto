---
title: "payments.uniqueStarGiftValueInfo"
description: "Telegram type payments.uniqueStarGiftValueInfo returning payments.UniqueStarGiftValueInfo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.uniqueStarGiftValueInfo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x512fe446"
---

## Signature

```tl
payments.uniqueStarGiftValueInfo#512fe446 flags:# last_sale_on_fragment:flags.1?true value_is_average:flags.6?true currency:string value:long initial_sale_date:int initial_sale_stars:long initial_sale_price:long last_sale_date:flags.0?int last_sale_price:flags.0?long floor_price:flags.2?long average_price:flags.3?long listed_count:flags.4?int fragment_listed_count:flags.5?int fragment_listed_url:flags.5?string = payments.UniqueStarGiftValueInfo;
```

## Result type

`payments.UniqueStarGiftValueInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| last_sale_on_fragment | flags.1?true | flags.1 | — |  |
| value_is_average | flags.6?true | flags.6 | — |  |
| currency | string | — | — |  |
| value | long | — | — |  |
| initial_sale_date | int | — | — |  |
| initial_sale_stars | long | — | — |  |
| initial_sale_price | long | — | — |  |
| last_sale_date | flags.0?int | flags.0 | — |  |
| last_sale_price | flags.0?long | flags.0 | — |  |
| floor_price | flags.2?long | flags.2 | — |  |
| average_price | flags.3?long | flags.3 | — |  |
| listed_count | flags.4?int | flags.4 | — |  |
| fragment_listed_count | flags.5?int | flags.5 | — |  |
| fragment_listed_url | flags.5?string | flags.5 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| last_sale_on_fragment | 1 | Controlled by `flags`; present when this bit is set. |
| value_is_average | 6 | Controlled by `flags`; present when this bit is set. |
| last_sale_date | 0 | Controlled by `flags`; present when this bit is set. |
| last_sale_price | 0 | Controlled by `flags`; present when this bit is set. |
| floor_price | 2 | Controlled by `flags`; present when this bit is set. |
| average_price | 3 | Controlled by `flags`; present when this bit is set. |
| listed_count | 4 | Controlled by `flags`; present when this bit is set. |
| fragment_listed_count | 5 | Controlled by `flags`; present when this bit is set. |
| fragment_listed_url | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsUniqueStarGiftValueInfo
```

Public access: `miniproto.raw.types.PaymentsUniqueStarGiftValueInfo`.

## Result family

[`payments.UniqueStarGiftValueInfo`](/reference/telegram/types/results/payments-unique-star-gift-value-info/)

## Relationships

- Result family: [`payments.UniqueStarGiftValueInfo`](/reference/telegram/types/results/payments-unique-star-gift-value-info/)
- Returned by: [`payments.getUniqueStarGiftValueInfo()`](/reference/telegram/functions/payments/get-unique-star-gift-value-info/)

[Schema sources](/reference/telegram/#provenance)
