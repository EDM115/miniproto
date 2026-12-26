# stats.pollStats

Source: https://edm115.github.io/miniproto/reference/telegram/types/stats/poll-stats/

## Signature

```tl
stats.pollStats#2999beed votes_graph:StatsGraph = stats.PollStats;
```

## Result type

`stats.PollStats`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| votes_graph | StatsGraph | — | — |  |

## Python binding

```python
from miniproto.raw.types import StatsPollStats
```

Public access: `miniproto.raw.types.StatsPollStats`.

## Result family

[`stats.PollStats`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-poll-stats.md)

## Relationships

- Result family: [`stats.PollStats`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-poll-stats.md)
- Returned by: [`stats.getPollStats()`](https://edm115.github.io/miniproto/reference/telegram/functions/stats/get-poll-stats.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
