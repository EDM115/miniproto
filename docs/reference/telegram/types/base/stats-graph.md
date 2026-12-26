---
title: "statsGraph"
description: "Telegram type statsGraph returning StatsGraph."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "statsGraph"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8ea464b6"
---

## Signature

```tl
statsGraph#8ea464b6 flags:# json:DataJSON zoom_token:flags.0?string = StatsGraph;
```

## Result type

`StatsGraph`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| json | DataJSON | — | — |  |
| zoom_token | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| zoom_token | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StatsGraph
```

Public access: `miniproto.raw.types.StatsGraph`.

## Result family

[`StatsGraph`](/reference/telegram/types/results/stats-graph/)

## Relationships

- Result family: [`StatsGraph`](/reference/telegram/types/results/stats-graph/)
- Related constructors: [`statsGraphAsync`](/reference/telegram/types/base/stats-graph-async/), [`statsGraphError`](/reference/telegram/types/base/stats-graph-error/)
- Accepted by: [`payments.starsRevenueStats`](/reference/telegram/types/payments/stars-revenue-stats/), [`stats.broadcastStats`](/reference/telegram/types/stats/broadcast-stats/), [`stats.megagroupStats`](/reference/telegram/types/stats/megagroup-stats/), [`stats.messageStats`](/reference/telegram/types/stats/message-stats/), [`stats.pollStats`](/reference/telegram/types/stats/poll-stats/), [`stats.storyStats`](/reference/telegram/types/stats/story-stats/)
- Returned by: [`stats.loadAsyncGraph()`](/reference/telegram/functions/stats/load-async-graph/)

[Schema sources](/reference/telegram/#provenance)
