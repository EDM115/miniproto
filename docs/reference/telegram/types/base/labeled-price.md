---
title: "labeledPrice"
description: "Telegram type labeledPrice returning LabeledPrice."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "labeledPrice"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xcb296bf8"
---

## Signature

```tl
labeledPrice#cb296bf8 label:string amount:long = LabeledPrice;
```

## Result type

`LabeledPrice`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| label | string | — | — |  |
| amount | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import LabeledPrice
```

Public access: `miniproto.raw.types.LabeledPrice`.

## Result family

[`LabeledPrice`](/reference/telegram/types/results/labeled-price/)

## Relationships

- Result family: [`LabeledPrice`](/reference/telegram/types/results/labeled-price/)
- Accepted by: [`invoice`](/reference/telegram/types/base/invoice/), [`shippingOption`](/reference/telegram/types/base/shipping-option/)

[Schema sources](/reference/telegram/#provenance)
