# starGiftAttributeBackdrop

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-backdrop/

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

[`StarGiftAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-gift-attribute.md)

## Relationships

- Result family: [`StarGiftAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-gift-attribute.md)
- Related constructors: [`starGiftAttributeModel`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-model.md), [`starGiftAttributeOriginalDetails`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-original-details.md), [`starGiftAttributePattern`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-pattern.md)
- Accepted by: [`payments.resaleStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/resale-star-gifts.md), [`payments.starGiftUpgradeAttributes`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-upgrade-attributes.md), [`payments.starGiftUpgradePreview`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-upgrade-preview.md), [`starGiftUnique`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-unique.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
