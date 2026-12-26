# payments.starGiftUpgradePreview

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-upgrade-preview/

## Signature

```tl
payments.starGiftUpgradePreview#3de1dfed sample_attributes:Vector<StarGiftAttribute> prices:Vector<StarGiftUpgradePrice> next_prices:Vector<StarGiftUpgradePrice> = payments.StarGiftUpgradePreview;
```

## Result type

`payments.StarGiftUpgradePreview`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| sample_attributes | Vector<StarGiftAttribute> | — | — |  |
| prices | Vector<StarGiftUpgradePrice> | — | — |  |
| next_prices | Vector<StarGiftUpgradePrice> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftUpgradePreview
```

Public access: `miniproto.raw.types.PaymentsStarGiftUpgradePreview`.

## Result family

[`payments.StarGiftUpgradePreview`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-upgrade-preview.md)

## Relationships

- Result family: [`payments.StarGiftUpgradePreview`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-upgrade-preview.md)
- Returned by: [`payments.getStarGiftUpgradePreview()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-star-gift-upgrade-preview.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
