# starGiftAttributeModel

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-model/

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

[`StarGiftAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-gift-attribute.md)

## Relationships

- Result family: [`StarGiftAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-gift-attribute.md)
- Related constructors: [`starGiftAttributeBackdrop`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-backdrop.md), [`starGiftAttributeOriginalDetails`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-original-details.md), [`starGiftAttributePattern`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-pattern.md)
- Accepted by: [`payments.resaleStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/resale-star-gifts.md), [`payments.starGiftUpgradeAttributes`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-upgrade-attributes.md), [`payments.starGiftUpgradePreview`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-upgrade-preview.md), [`starGiftUnique`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-unique.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
