---
title: "stats.pollStats"
description: "Telegram type stats.pollStats returning stats.PollStats."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stats.pollStats"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stats"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2999beed"
---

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

[`stats.PollStats`](/reference/telegram/types/results/stats-poll-stats/)

## Relationships

- Result family: [`stats.PollStats`](/reference/telegram/types/results/stats-poll-stats/)
- Returned by: [`stats.getPollStats()`](/reference/telegram/functions/stats/get-poll-stats/)

[Schema sources](/reference/telegram/#provenance)
