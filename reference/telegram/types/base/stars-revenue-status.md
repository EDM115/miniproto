# starsRevenueStatus

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/stars-revenue-status/

## Signature

```tl
starsRevenueStatus#febe5491 flags:# withdrawal_enabled:flags.0?true current_balance:StarsAmount available_balance:StarsAmount overall_revenue:StarsAmount next_withdrawal_at:flags.1?int = StarsRevenueStatus;
```

## Result type

`StarsRevenueStatus`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| withdrawal_enabled | flags.0?true | flags.0 | — |  |
| current_balance | StarsAmount | — | — |  |
| available_balance | StarsAmount | — | — |  |
| overall_revenue | StarsAmount | — | — |  |
| next_withdrawal_at | flags.1?int | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| withdrawal_enabled | 0 | Controlled by `flags`; present when this bit is set. |
| next_withdrawal_at | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarsRevenueStatus
```

Public access: `miniproto.raw.types.StarsRevenueStatus`.

## Result family

[`StarsRevenueStatus`](https://edm115.github.io/miniproto/reference/telegram/types/results/stars-revenue-status.md)

## Relationships

- Result family: [`StarsRevenueStatus`](https://edm115.github.io/miniproto/reference/telegram/types/results/stars-revenue-status.md)
- Accepted by: [`payments.starsRevenueStats`](https://edm115.github.io/miniproto/reference/telegram/types/payments/stars-revenue-stats.md), [`updateStarsRevenueStatus`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-stars-revenue-status.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
