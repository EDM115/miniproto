---
title: "starGiftAttributeIdBackdrop"
description: "Telegram type starGiftAttributeIdBackdrop returning StarGiftAttributeId."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starGiftAttributeIdBackdrop"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x1f01c757"
---

## Signature

```tl
starGiftAttributeIdBackdrop#1f01c757 backdrop_id:int = StarGiftAttributeId;
```

## Result type

`StarGiftAttributeId`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| backdrop_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import StarGiftAttributeIdBackdrop
```

Public access: `miniproto.raw.types.StarGiftAttributeIdBackdrop`.

## Result family

[`StarGiftAttributeId`](/reference/telegram/types/results/star-gift-attribute-id/)

## Relationships

- Result family: [`StarGiftAttributeId`](/reference/telegram/types/results/star-gift-attribute-id/)
- Related constructors: [`starGiftAttributeIdModel`](/reference/telegram/types/base/star-gift-attribute-id-model/), [`starGiftAttributeIdPattern`](/reference/telegram/types/base/star-gift-attribute-id-pattern/)
- Accepted by: [`payments.getResaleStarGifts()`](/reference/telegram/functions/payments/get-resale-star-gifts/), [`payments.getResaleStarGiftsMerged()`](/reference/telegram/functions/payments/get-resale-star-gifts-merged/), [`starGiftAttributeCounter`](/reference/telegram/types/base/star-gift-attribute-counter/)

[Schema sources](/reference/telegram/#provenance)
