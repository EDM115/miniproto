# starGiftAttributePattern

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-pattern/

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

[`StarGiftAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-gift-attribute.md)

## Relationships

- Result family: [`StarGiftAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-gift-attribute.md)
- Related constructors: [`starGiftAttributeBackdrop`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-backdrop.md), [`starGiftAttributeModel`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-model.md), [`starGiftAttributeOriginalDetails`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-original-details.md)
- Accepted by: [`payments.resaleStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/resale-star-gifts.md), [`payments.starGiftUpgradeAttributes`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-upgrade-attributes.md), [`payments.starGiftUpgradePreview`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-upgrade-preview.md), [`starGiftUnique`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-unique.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
