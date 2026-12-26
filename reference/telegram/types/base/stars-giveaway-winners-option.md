# starsGiveawayWinnersOption

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/stars-giveaway-winners-option/

## Signature

```tl
starsGiveawayWinnersOption#54236209 flags:# default:flags.0?true users:int per_user_stars:long = StarsGiveawayWinnersOption;
```

## Result type

`StarsGiveawayWinnersOption`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| default | flags.0?true | flags.0 | — |  |
| users | int | — | — |  |
| per_user_stars | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| default | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarsGiveawayWinnersOption
```

Public access: `miniproto.raw.types.StarsGiveawayWinnersOption`.

## Result family

[`StarsGiveawayWinnersOption`](https://edm115.github.io/miniproto/reference/telegram/types/results/stars-giveaway-winners-option.md)

## Relationships

- Result family: [`StarsGiveawayWinnersOption`](https://edm115.github.io/miniproto/reference/telegram/types/results/stars-giveaway-winners-option.md)
- Accepted by: [`starsGiveawayOption`](https://edm115.github.io/miniproto/reference/telegram/types/base/stars-giveaway-option.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
