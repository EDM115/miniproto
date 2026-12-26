---
title: "payments.starsRevenueStats"
description: "Telegram type payments.starsRevenueStats returning payments.StarsRevenueStats."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starsRevenueStats"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x6c207376"
---

## Signature

```tl
payments.starsRevenueStats#6c207376 flags:# top_hours_graph:flags.0?StatsGraph revenue_graph:StatsGraph status:StarsRevenueStatus usd_rate:double = payments.StarsRevenueStats;
```

## Result type

`payments.StarsRevenueStats`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| top_hours_graph | flags.0?StatsGraph | flags.0 | — |  |
| revenue_graph | StatsGraph | — | — |  |
| status | StarsRevenueStatus | — | — |  |
| usd_rate | double | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| top_hours_graph | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsStarsRevenueStats
```

Public access: `miniproto.raw.types.PaymentsStarsRevenueStats`.

## Result family

[`payments.StarsRevenueStats`](/reference/telegram/types/results/payments-stars-revenue-stats/)

## Relationships

- Result family: [`payments.StarsRevenueStats`](/reference/telegram/types/results/payments-stars-revenue-stats/)
- Returned by: [`payments.getStarsRevenueStats()`](/reference/telegram/functions/payments/get-stars-revenue-stats/)

[Schema sources](/reference/telegram/#provenance)
