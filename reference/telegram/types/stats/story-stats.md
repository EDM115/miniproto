# stats.storyStats

Source: https://edm115.github.io/miniproto/reference/telegram/types/stats/story-stats/

## Signature

```tl
stats.storyStats#50cd067c views_graph:StatsGraph reactions_by_emotion_graph:StatsGraph = stats.StoryStats;
```

## Result type

`stats.StoryStats`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| views_graph | StatsGraph | — | — |  |
| reactions_by_emotion_graph | StatsGraph | — | — |  |

## Python binding

```python
from miniproto.raw.types import StatsStoryStats
```

Public access: `miniproto.raw.types.StatsStoryStats`.

## Result family

[`stats.StoryStats`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-story-stats.md)

## Relationships

- Result family: [`stats.StoryStats`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-story-stats.md)
- Returned by: [`stats.getStoryStats()`](https://edm115.github.io/miniproto/reference/telegram/functions/stats/get-story-stats.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
