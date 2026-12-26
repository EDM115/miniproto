---
title: "starGiftCollection"
description: "Telegram type starGiftCollection returning StarGiftCollection."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starGiftCollection"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9d6b13b0"
---

## Signature

```tl
starGiftCollection#9d6b13b0 flags:# collection_id:int title:string icon:flags.0?Document gifts_count:int hash:long = StarGiftCollection;
```

## Result type

`StarGiftCollection`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| collection_id | int | — | — |  |
| title | string | — | — |  |
| icon | flags.0?Document | flags.0 | — |  |
| gifts_count | int | — | — |  |
| hash | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| icon | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarGiftCollection
```

Public access: `miniproto.raw.types.StarGiftCollection`.

## Result family

[`StarGiftCollection`](/reference/telegram/types/results/star-gift-collection/)

## Relationships

- Result family: [`StarGiftCollection`](/reference/telegram/types/results/star-gift-collection/)
- Accepted by: [`payments.starGiftCollections`](/reference/telegram/types/payments/star-gift-collections/)
- Returned by: [`payments.createStarGiftCollection()`](/reference/telegram/functions/payments/create-star-gift-collection/), [`payments.updateStarGiftCollection()`](/reference/telegram/functions/payments/update-star-gift-collection/)

[Schema sources](/reference/telegram/#provenance)
