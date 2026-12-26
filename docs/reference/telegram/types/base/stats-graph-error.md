---
title: "statsGraphError"
description: "Telegram type statsGraphError returning StatsGraph."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "statsGraphError"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xbedc9822"
---

## Signature

```tl
statsGraphError#bedc9822 error:string = StatsGraph;
```

## Result type

`StatsGraph`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| error | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import StatsGraphError
```

Public access: `miniproto.raw.types.StatsGraphError`.

## Result family

[`StatsGraph`](/reference/telegram/types/results/stats-graph/)

## Relationships

- Result family: [`StatsGraph`](/reference/telegram/types/results/stats-graph/)
- Related constructors: [`statsGraph`](/reference/telegram/types/base/stats-graph/), [`statsGraphAsync`](/reference/telegram/types/base/stats-graph-async/)
- Accepted by: [`payments.starsRevenueStats`](/reference/telegram/types/payments/stars-revenue-stats/), [`stats.broadcastStats`](/reference/telegram/types/stats/broadcast-stats/), [`stats.megagroupStats`](/reference/telegram/types/stats/megagroup-stats/), [`stats.messageStats`](/reference/telegram/types/stats/message-stats/), [`stats.pollStats`](/reference/telegram/types/stats/poll-stats/), [`stats.storyStats`](/reference/telegram/types/stats/story-stats/)
- Returned by: [`stats.loadAsyncGraph()`](/reference/telegram/functions/stats/load-async-graph/)

[Schema sources](/reference/telegram/#provenance)
