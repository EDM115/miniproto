---
title: "payments.starGiftCollections"
description: "Telegram type payments.starGiftCollections returning payments.StarGiftCollections."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starGiftCollections"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8a2932f3"
---

## Signature

```tl
payments.starGiftCollections#8a2932f3 collections:Vector<StarGiftCollection> = payments.StarGiftCollections;
```

## Result type

`payments.StarGiftCollections`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| collections | Vector<StarGiftCollection> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftCollections
```

Public access: `miniproto.raw.types.PaymentsStarGiftCollections`.

## Result family

[`payments.StarGiftCollections`](/reference/telegram/types/results/payments-star-gift-collections/)

## Relationships

- Result family: [`payments.StarGiftCollections`](/reference/telegram/types/results/payments-star-gift-collections/)
- Related constructors: [`payments.starGiftCollectionsNotModified`](/reference/telegram/types/payments/star-gift-collections-not-modified/)
- Returned by: [`payments.getStarGiftCollections()`](/reference/telegram/functions/payments/get-star-gift-collections/)

[Schema sources](/reference/telegram/#provenance)
