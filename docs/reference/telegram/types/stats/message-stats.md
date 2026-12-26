---
title: "stats.messageStats"
description: "Telegram type stats.messageStats returning stats.MessageStats."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stats.messageStats"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stats"
layer: 238
schema_source: "tdlib"
constructor_id: "0x7fe91c14"
---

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

[`stats.MessageStats`](/reference/telegram/types/results/stats-message-stats/)

## Relationships

- Result family: [`stats.MessageStats`](/reference/telegram/types/results/stats-message-stats/)
- Returned by: [`stats.getMessageStats()`](/reference/telegram/functions/stats/get-message-stats/)

[Schema sources](/reference/telegram/#provenance)
