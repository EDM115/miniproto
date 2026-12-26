# payments.starsRevenueStats

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/stars-revenue-stats/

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

[`payments.StarsRevenueStats`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-stars-revenue-stats.md)

## Relationships

- Result family: [`payments.StarsRevenueStats`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-stars-revenue-stats.md)
- Returned by: [`payments.getStarsRevenueStats()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-revenue-stats.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
