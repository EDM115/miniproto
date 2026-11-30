---
title: "starGiftAttributePattern"
description: "Telegram type starGiftAttributePattern returning StarGiftAttribute."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starGiftAttributePattern"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x4e7085ea"
---

## Signature

```tl
starGiftAttributePattern#4e7085ea name:string document:Document rarity:StarGiftAttributeRarity = StarGiftAttribute;
```

## Result type

`StarGiftAttribute`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| name | string | — | — |  |
| document | Document | — | — |  |
| rarity | StarGiftAttributeRarity | — | — |  |

## Python binding

```python
from miniproto.raw.types import StarGiftAttributePattern
```

Public access: `miniproto.raw.types.StarGiftAttributePattern`.

## Result family

[`StarGiftAttribute`](/reference/telegram/types/results/star-gift-attribute/)

## Relationships

- Result family: [`StarGiftAttribute`](/reference/telegram/types/results/star-gift-attribute/)
- Related constructors: [`starGiftAttributeBackdrop`](/reference/telegram/types/base/star-gift-attribute-backdrop/), [`starGiftAttributeModel`](/reference/telegram/types/base/star-gift-attribute-model/), [`starGiftAttributeOriginalDetails`](/reference/telegram/types/base/star-gift-attribute-original-details/)
- Accepted by: [`payments.resaleStarGifts`](/reference/telegram/types/payments/resale-star-gifts/), [`payments.starGiftUpgradeAttributes`](/reference/telegram/types/payments/star-gift-upgrade-attributes/), [`payments.starGiftUpgradePreview`](/reference/telegram/types/payments/star-gift-upgrade-preview/), [`starGiftUnique`](/reference/telegram/types/base/star-gift-unique/)

[Schema sources](/reference/telegram/#provenance)
