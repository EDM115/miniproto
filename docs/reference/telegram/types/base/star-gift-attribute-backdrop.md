---
title: "starGiftAttributeBackdrop"
description: "Telegram type starGiftAttributeBackdrop returning StarGiftAttribute."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starGiftAttributeBackdrop"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x9f2504e4"
---

## Signature

```tl
starGiftAttributeBackdrop#9f2504e4 name:string backdrop_id:int center_color:int edge_color:int pattern_color:int text_color:int rarity:StarGiftAttributeRarity = StarGiftAttribute;
```

## Result type

`StarGiftAttribute`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| name | string | — | — |  |
| backdrop_id | int | — | — |  |
| center_color | int | — | — |  |
| edge_color | int | — | — |  |
| pattern_color | int | — | — |  |
| text_color | int | — | — |  |
| rarity | StarGiftAttributeRarity | — | — |  |

## Python binding

```python
from miniproto.raw.types import StarGiftAttributeBackdrop
```

Public access: `miniproto.raw.types.StarGiftAttributeBackdrop`.

## Result family

[`StarGiftAttribute`](/reference/telegram/types/results/star-gift-attribute/)

## Relationships

- Result family: [`StarGiftAttribute`](/reference/telegram/types/results/star-gift-attribute/)
- Related constructors: [`starGiftAttributeModel`](/reference/telegram/types/base/star-gift-attribute-model/), [`starGiftAttributeOriginalDetails`](/reference/telegram/types/base/star-gift-attribute-original-details/), [`starGiftAttributePattern`](/reference/telegram/types/base/star-gift-attribute-pattern/)
- Accepted by: [`payments.resaleStarGifts`](/reference/telegram/types/payments/resale-star-gifts/), [`payments.starGiftUpgradeAttributes`](/reference/telegram/types/payments/star-gift-upgrade-attributes/), [`payments.starGiftUpgradePreview`](/reference/telegram/types/payments/star-gift-upgrade-preview/), [`starGiftUnique`](/reference/telegram/types/base/star-gift-unique/)

[Schema sources](/reference/telegram/#provenance)
