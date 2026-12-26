# stats.publicForwards

Source: https://edm115.github.io/miniproto/reference/telegram/types/stats/public-forwards/

## Signature

```tl
stats.publicForwards#93037e20 flags:# count:int forwards:Vector<PublicForward> next_offset:flags.0?string chats:Vector<Chat> users:Vector<User> = stats.PublicForwards;
```

## Result type

`stats.PublicForwards`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| forwards | Vector<PublicForward> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StatsPublicForwards
```

Public access: `miniproto.raw.types.StatsPublicForwards`.

## Result family

[`stats.PublicForwards`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-public-forwards.md)

## Relationships

- Result family: [`stats.PublicForwards`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-public-forwards.md)
- Returned by: [`stats.getMessagePublicForwards()`](https://edm115.github.io/miniproto/reference/telegram/functions/stats/get-message-public-forwards.md), [`stats.getStoryPublicForwards()`](https://edm115.github.io/miniproto/reference/telegram/functions/stats/get-story-public-forwards.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
