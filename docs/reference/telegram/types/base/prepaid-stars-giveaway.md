---
title: "prepaidStarsGiveaway"
description: "Telegram type prepaidStarsGiveaway returning PrepaidGiveaway."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "prepaidStarsGiveaway"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x9a9d77e0"
---

## Signature

```tl
prepaidStarsGiveaway#9a9d77e0 id:long stars:long quantity:int boosts:int date:int = PrepaidGiveaway;
```

## Result type

`PrepaidGiveaway`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| stars | long | — | — |  |
| quantity | int | — | — |  |
| boosts | int | — | — |  |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import PrepaidStarsGiveaway
```

Public access: `miniproto.raw.types.PrepaidStarsGiveaway`.

## Result family

[`PrepaidGiveaway`](/reference/telegram/types/results/prepaid-giveaway/)

## Relationships

- Result family: [`PrepaidGiveaway`](/reference/telegram/types/results/prepaid-giveaway/)
- Related constructors: [`prepaidGiveaway`](/reference/telegram/types/base/prepaid-giveaway/)
- Accepted by: [`premium.boostsStatus`](/reference/telegram/types/premium/boosts-status/)

[Schema sources](/reference/telegram/#provenance)
