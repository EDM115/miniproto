# statsGraph

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/stats-graph/

## Signature

```tl
statsGraph#8ea464b6 flags:# json:DataJSON zoom_token:flags.0?string = StatsGraph;
```

## Result type

`StatsGraph`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| json | DataJSON | — | — |  |
| zoom_token | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| zoom_token | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StatsGraph
```

Public access: `miniproto.raw.types.StatsGraph`.

## Result family

[`StatsGraph`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-graph.md)

## Relationships

- Result family: [`StatsGraph`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-graph.md)
- Related constructors: [`statsGraphAsync`](https://edm115.github.io/miniproto/reference/telegram/types/base/stats-graph-async.md), [`statsGraphError`](https://edm115.github.io/miniproto/reference/telegram/types/base/stats-graph-error.md)
- Accepted by: [`payments.starsRevenueStats`](https://edm115.github.io/miniproto/reference/telegram/types/payments/stars-revenue-stats.md), [`stats.broadcastStats`](https://edm115.github.io/miniproto/reference/telegram/types/stats/broadcast-stats.md), [`stats.megagroupStats`](https://edm115.github.io/miniproto/reference/telegram/types/stats/megagroup-stats.md), [`stats.messageStats`](https://edm115.github.io/miniproto/reference/telegram/types/stats/message-stats.md), [`stats.pollStats`](https://edm115.github.io/miniproto/reference/telegram/types/stats/poll-stats.md), [`stats.storyStats`](https://edm115.github.io/miniproto/reference/telegram/types/stats/story-stats.md)
- Returned by: [`stats.loadAsyncGraph()`](https://edm115.github.io/miniproto/reference/telegram/functions/stats/load-async-graph.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
