# premium.boostsStatus

Source: https://edm115.github.io/miniproto/reference/telegram/types/premium/boosts-status/

## Signature

```tl
premium.boostsStatus#4959427a flags:# my_boost:flags.2?true level:int current_level_boosts:int boosts:int gift_boosts:flags.4?int next_level_boosts:flags.0?int premium_audience:flags.1?StatsPercentValue boost_url:string prepaid_giveaways:flags.3?Vector<PrepaidGiveaway> my_boost_slots:flags.2?Vector<int> = premium.BoostsStatus;
```

## Result type

`premium.BoostsStatus`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| my_boost | flags.2?true | flags.2 | — |  |
| level | int | — | — |  |
| current_level_boosts | int | — | — |  |
| boosts | int | — | — |  |
| gift_boosts | flags.4?int | flags.4 | — |  |
| next_level_boosts | flags.0?int | flags.0 | — |  |
| premium_audience | flags.1?StatsPercentValue | flags.1 | — |  |
| boost_url | string | — | — |  |
| prepaid_giveaways | flags.3?Vector<PrepaidGiveaway> | flags.3 | — |  |
| my_boost_slots | flags.2?Vector<int> | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| my_boost | 2 | Controlled by `flags`; present when this bit is set. |
| gift_boosts | 4 | Controlled by `flags`; present when this bit is set. |
| next_level_boosts | 0 | Controlled by `flags`; present when this bit is set. |
| premium_audience | 1 | Controlled by `flags`; present when this bit is set. |
| prepaid_giveaways | 3 | Controlled by `flags`; present when this bit is set. |
| my_boost_slots | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PremiumBoostsStatus
```

Public access: `miniproto.raw.types.PremiumBoostsStatus`.

## Result family

[`premium.BoostsStatus`](https://edm115.github.io/miniproto/reference/telegram/types/results/premium-boosts-status.md)

## Relationships

- Result family: [`premium.BoostsStatus`](https://edm115.github.io/miniproto/reference/telegram/types/results/premium-boosts-status.md)
- Returned by: [`premium.getBoostsStatus()`](https://edm115.github.io/miniproto/reference/telegram/functions/premium/get-boosts-status.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
