---
title: "statsGraphAsync"
description: "Telegram type statsGraphAsync returning StatsGraph."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "statsGraphAsync"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4a27eb2d"
---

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

[`StatsGraph`](/reference/telegram/types/results/stats-graph/)

## Relationships

- Result family: [`StatsGraph`](/reference/telegram/types/results/stats-graph/)
- Related constructors: [`statsGraph`](/reference/telegram/types/base/stats-graph/), [`statsGraphError`](/reference/telegram/types/base/stats-graph-error/)
- Accepted by: [`payments.starsRevenueStats`](/reference/telegram/types/payments/stars-revenue-stats/), [`stats.broadcastStats`](/reference/telegram/types/stats/broadcast-stats/), [`stats.megagroupStats`](/reference/telegram/types/stats/megagroup-stats/), [`stats.messageStats`](/reference/telegram/types/stats/message-stats/), [`stats.pollStats`](/reference/telegram/types/stats/poll-stats/), [`stats.storyStats`](/reference/telegram/types/stats/story-stats/)
- Returned by: [`stats.loadAsyncGraph()`](/reference/telegram/functions/stats/load-async-graph/)

[Schema sources](/reference/telegram/#provenance)
