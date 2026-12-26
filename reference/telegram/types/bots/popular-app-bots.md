# bots.popularAppBots

Source: https://edm115.github.io/miniproto/reference/telegram/types/bots/popular-app-bots/

## Signature

```tl
bots.popularAppBots#1991b13b flags:# next_offset:flags.0?string users:Vector<User> = bots.PopularAppBots;
```

## Result type

`bots.PopularAppBots`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| next_offset | flags.0?string | flags.0 | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotsPopularAppBots
```

Public access: `miniproto.raw.types.BotsPopularAppBots`.

## Result family

[`bots.PopularAppBots`](https://edm115.github.io/miniproto/reference/telegram/types/results/bots-popular-app-bots.md)

## Relationships

- Result family: [`bots.PopularAppBots`](https://edm115.github.io/miniproto/reference/telegram/types/results/bots-popular-app-bots.md)
- Returned by: [`bots.getPopularAppBots()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-popular-app-bots.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
