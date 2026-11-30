---
title: "starGiftAttributeModel"
description: "Telegram type starGiftAttributeModel returning StarGiftAttribute."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starGiftAttributeModel"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x565251e2"
---

## Signature

```tl
starGiftAttributeModel#565251e2 flags:# crafted:flags.0?true name:string document:Document rarity:StarGiftAttributeRarity = StarGiftAttribute;
```

## Result type

`StarGiftAttribute`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| crafted | flags.0?true | flags.0 | — |  |
| name | string | — | — |  |
| document | Document | — | — |  |
| rarity | StarGiftAttributeRarity | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| crafted | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarGiftAttributeModel
```

Public access: `miniproto.raw.types.StarGiftAttributeModel`.

## Result family

[`StarGiftAttribute`](/reference/telegram/types/results/star-gift-attribute/)

## Relationships

- Result family: [`StarGiftAttribute`](/reference/telegram/types/results/star-gift-attribute/)
- Related constructors: [`starGiftAttributeBackdrop`](/reference/telegram/types/base/star-gift-attribute-backdrop/), [`starGiftAttributeOriginalDetails`](/reference/telegram/types/base/star-gift-attribute-original-details/), [`starGiftAttributePattern`](/reference/telegram/types/base/star-gift-attribute-pattern/)
- Accepted by: [`payments.resaleStarGifts`](/reference/telegram/types/payments/resale-star-gifts/), [`payments.starGiftUpgradeAttributes`](/reference/telegram/types/payments/star-gift-upgrade-attributes/), [`payments.starGiftUpgradePreview`](/reference/telegram/types/payments/star-gift-upgrade-preview/), [`starGiftUnique`](/reference/telegram/types/base/star-gift-unique/)

[Schema sources](/reference/telegram/#provenance)
