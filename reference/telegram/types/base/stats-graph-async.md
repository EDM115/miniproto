# statsGraphAsync

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/stats-graph-async/

## Signature

```tl
statsGraphAsync#4a27eb2d token:string = StatsGraph;
```

## Result type

`StatsGraph`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| token | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import StatsGraphAsync
```

Public access: `miniproto.raw.types.StatsGraphAsync`.

## Result family

[`StatsGraph`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-graph.md)

## Relationships

- Result family: [`StatsGraph`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-graph.md)
- Related constructors: [`statsGraph`](https://edm115.github.io/miniproto/reference/telegram/types/base/stats-graph.md), [`statsGraphError`](https://edm115.github.io/miniproto/reference/telegram/types/base/stats-graph-error.md)
- Accepted by: [`payments.starsRevenueStats`](https://edm115.github.io/miniproto/reference/telegram/types/payments/stars-revenue-stats.md), [`stats.broadcastStats`](https://edm115.github.io/miniproto/reference/telegram/types/stats/broadcast-stats.md), [`stats.megagroupStats`](https://edm115.github.io/miniproto/reference/telegram/types/stats/megagroup-stats.md), [`stats.messageStats`](https://edm115.github.io/miniproto/reference/telegram/types/stats/message-stats.md), [`stats.pollStats`](https://edm115.github.io/miniproto/reference/telegram/types/stats/poll-stats.md), [`stats.storyStats`](https://edm115.github.io/miniproto/reference/telegram/types/stats/story-stats.md)
- Returned by: [`stats.loadAsyncGraph()`](https://edm115.github.io/miniproto/reference/telegram/functions/stats/load-async-graph.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
