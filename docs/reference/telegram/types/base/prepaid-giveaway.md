---
title: "prepaidGiveaway"
description: "Telegram type prepaidGiveaway returning PrepaidGiveaway."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "prepaidGiveaway"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xb2539d54"
---

## Signature

```tl
prepaidGiveaway#b2539d54 id:long months:int quantity:int date:int = PrepaidGiveaway;
```

## Result type

`PrepaidGiveaway`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| months | int | — | — |  |
| quantity | int | — | — |  |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import PrepaidGiveaway
```

Public access: `miniproto.raw.types.PrepaidGiveaway`.

## Result family

[`PrepaidGiveaway`](/reference/telegram/types/results/prepaid-giveaway/)

## Relationships

- Result family: [`PrepaidGiveaway`](/reference/telegram/types/results/prepaid-giveaway/)
- Related constructors: [`prepaidStarsGiveaway`](/reference/telegram/types/base/prepaid-stars-giveaway/)
- Accepted by: [`premium.boostsStatus`](/reference/telegram/types/premium/boosts-status/)

[Schema sources](/reference/telegram/#provenance)
