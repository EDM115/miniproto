# stats.messageStats

Source: https://edm115.github.io/miniproto/reference/telegram/types/stats/message-stats/

## Signature

```tl
stats.messageStats#7fe91c14 views_graph:StatsGraph reactions_by_emotion_graph:StatsGraph = stats.MessageStats;
```

## Result type

`stats.MessageStats`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| views_graph | StatsGraph | — | — |  |
| reactions_by_emotion_graph | StatsGraph | — | — |  |

## Python binding

```python
from miniproto.raw.types import StatsMessageStats
```

Public access: `miniproto.raw.types.StatsMessageStats`.

## Result family

[`stats.MessageStats`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-message-stats.md)

## Relationships

- Result family: [`stats.MessageStats`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-message-stats.md)
- Returned by: [`stats.getMessageStats()`](https://edm115.github.io/miniproto/reference/telegram/functions/stats/get-message-stats.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
