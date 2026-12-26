---
title: "payments.starGiftUpgradePreview"
description: "Telegram type payments.starGiftUpgradePreview returning payments.StarGiftUpgradePreview."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starGiftUpgradePreview"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3de1dfed"
---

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

[`payments.StarGiftUpgradePreview`](/reference/telegram/types/results/payments-star-gift-upgrade-preview/)

## Relationships

- Result family: [`payments.StarGiftUpgradePreview`](/reference/telegram/types/results/payments-star-gift-upgrade-preview/)
- Returned by: [`payments.getStarGiftUpgradePreview()`](/reference/telegram/functions/payments/get-star-gift-upgrade-preview/)

[Schema sources](/reference/telegram/#provenance)
