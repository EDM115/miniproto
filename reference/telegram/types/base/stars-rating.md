# starsRating

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/stars-rating/

## Signature

```tl
starsRating#1b0e4f07 flags:# level:int current_level_stars:long stars:long next_level_stars:flags.0?long = StarsRating;
```

## Result type

`StarsRating`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| level | int | — | — |  |
| current_level_stars | long | — | — |  |
| stars | long | — | — |  |
| next_level_stars | flags.0?long | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_level_stars | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarsRating
```

Public access: `miniproto.raw.types.StarsRating`.

## Result family

[`StarsRating`](https://edm115.github.io/miniproto/reference/telegram/types/results/stars-rating.md)

## Relationships

- Result family: [`StarsRating`](https://edm115.github.io/miniproto/reference/telegram/types/results/stars-rating.md)
- Accepted by: [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
