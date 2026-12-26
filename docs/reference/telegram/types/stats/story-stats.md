---
title: "stats.storyStats"
description: "Telegram type stats.storyStats returning stats.StoryStats."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stats.storyStats"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stats"
layer: 238
schema_source: "tdlib"
constructor_id: "0x50cd067c"
---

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

[`stats.StoryStats`](/reference/telegram/types/results/stats-story-stats/)

## Relationships

- Result family: [`stats.StoryStats`](/reference/telegram/types/results/stats-story-stats/)
- Returned by: [`stats.getStoryStats()`](/reference/telegram/functions/stats/get-story-stats/)

[Schema sources](/reference/telegram/#provenance)
