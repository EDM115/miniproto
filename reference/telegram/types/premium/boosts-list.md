# premium.boostsList

Source: https://edm115.github.io/miniproto/reference/telegram/types/premium/boosts-list/

## Signature

```tl
premium.boostsList#86f8613c flags:# count:int boosts:Vector<Boost> next_offset:flags.0?string users:Vector<User> = premium.BoostsList;
```

## Result type

`premium.BoostsList`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| boosts | Vector<Boost> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PremiumBoostsList
```

Public access: `miniproto.raw.types.PremiumBoostsList`.

## Result family

[`premium.BoostsList`](https://edm115.github.io/miniproto/reference/telegram/types/results/premium-boosts-list.md)

## Relationships

- Result family: [`premium.BoostsList`](https://edm115.github.io/miniproto/reference/telegram/types/results/premium-boosts-list.md)
- Returned by: [`premium.getBoostsList()`](https://edm115.github.io/miniproto/reference/telegram/functions/premium/get-boosts-list.md), [`premium.getUserBoosts()`](https://edm115.github.io/miniproto/reference/telegram/functions/premium/get-user-boosts.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
