# starGiftAttributeOriginalDetails

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-original-details/

## Signature

```tl
starGiftAttributeOriginalDetails#e0bff26c flags:# sender_id:flags.0?Peer recipient_id:Peer date:int message:flags.1?TextWithEntities = StarGiftAttribute;
```

## Result type

`StarGiftAttribute`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| sender_id | flags.0?Peer | flags.0 | — |  |
| recipient_id | Peer | — | — |  |
| date | int | — | — |  |
| message | flags.1?TextWithEntities | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| sender_id | 0 | Controlled by `flags`; present when this bit is set. |
| message | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarGiftAttributeOriginalDetails
```

Public access: `miniproto.raw.types.StarGiftAttributeOriginalDetails`.

## Result family

[`StarGiftAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-gift-attribute.md)

## Relationships

- Result family: [`StarGiftAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-gift-attribute.md)
- Related constructors: [`starGiftAttributeBackdrop`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-backdrop.md), [`starGiftAttributeModel`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-model.md), [`starGiftAttributePattern`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-pattern.md)
- Accepted by: [`payments.resaleStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/resale-star-gifts.md), [`payments.starGiftUpgradeAttributes`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-upgrade-attributes.md), [`payments.starGiftUpgradePreview`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-upgrade-preview.md), [`starGiftUnique`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-unique.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
