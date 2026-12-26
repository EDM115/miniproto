# starGiftCollection

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-collection/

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

[`StarGiftCollection`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-gift-collection.md)

## Relationships

- Result family: [`StarGiftCollection`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-gift-collection.md)
- Accepted by: [`payments.starGiftCollections`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-collections.md)
- Returned by: [`payments.createStarGiftCollection()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/create-star-gift-collection.md), [`payments.updateStarGiftCollection()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/update-star-gift-collection.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
