# stats.broadcastStats

Source: https://edm115.github.io/miniproto/reference/telegram/types/stats/broadcast-stats/

## Signature

```tl
stats.broadcastStats#396ca5fc period:StatsDateRangeDays followers:StatsAbsValueAndPrev views_per_post:StatsAbsValueAndPrev shares_per_post:StatsAbsValueAndPrev reactions_per_post:StatsAbsValueAndPrev views_per_story:StatsAbsValueAndPrev shares_per_story:StatsAbsValueAndPrev reactions_per_story:StatsAbsValueAndPrev enabled_notifications:StatsPercentValue growth_graph:StatsGraph followers_graph:StatsGraph mute_graph:StatsGraph top_hours_graph:StatsGraph interactions_graph:StatsGraph iv_interactions_graph:StatsGraph views_by_source_graph:StatsGraph new_followers_by_source_graph:StatsGraph languages_graph:StatsGraph reactions_by_emotion_graph:StatsGraph story_interactions_graph:StatsGraph story_reactions_by_emotion_graph:StatsGraph recent_posts_interactions:Vector<PostInteractionCounters> = stats.BroadcastStats;
```

## Result type

`stats.BroadcastStats`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| period | StatsDateRangeDays | — | — |  |
| followers | StatsAbsValueAndPrev | — | — |  |
| views_per_post | StatsAbsValueAndPrev | — | — |  |
| shares_per_post | StatsAbsValueAndPrev | — | — |  |
| reactions_per_post | StatsAbsValueAndPrev | — | — |  |
| views_per_story | StatsAbsValueAndPrev | — | — |  |
| shares_per_story | StatsAbsValueAndPrev | — | — |  |
| reactions_per_story | StatsAbsValueAndPrev | — | — |  |
| enabled_notifications | StatsPercentValue | — | — |  |
| growth_graph | StatsGraph | — | — |  |
| followers_graph | StatsGraph | — | — |  |
| mute_graph | StatsGraph | — | — |  |
| top_hours_graph | StatsGraph | — | — |  |
| interactions_graph | StatsGraph | — | — |  |
| iv_interactions_graph | StatsGraph | — | — |  |
| views_by_source_graph | StatsGraph | — | — |  |
| new_followers_by_source_graph | StatsGraph | — | — |  |
| languages_graph | StatsGraph | — | — |  |
| reactions_by_emotion_graph | StatsGraph | — | — |  |
| story_interactions_graph | StatsGraph | — | — |  |
| story_reactions_by_emotion_graph | StatsGraph | — | — |  |
| recent_posts_interactions | Vector<PostInteractionCounters> | — | — |  |

## Python binding

```python
from miniproto.raw.types import StatsBroadcastStats
```

Public access: `miniproto.raw.types.StatsBroadcastStats`.

## Result family

[`stats.BroadcastStats`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-broadcast-stats.md)

## Relationships

- Result family: [`stats.BroadcastStats`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-broadcast-stats.md)
- Returned by: [`stats.getBroadcastStats()`](https://edm115.github.io/miniproto/reference/telegram/functions/stats/get-broadcast-stats.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
