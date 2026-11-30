---
title: "statsDateRangeDays"
description: "Telegram type statsDateRangeDays returning StatsDateRangeDays."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "statsDateRangeDays"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xb637edaf"
---

## Signature

```tl
statsDateRangeDays#b637edaf min_date:int max_date:int = StatsDateRangeDays;
```

## Result type

`StatsDateRangeDays`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| min_date | int | — | — |  |
| max_date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import StatsDateRangeDays
```

Public access: `miniproto.raw.types.StatsDateRangeDays`.

## Result family

[`StatsDateRangeDays`](/reference/telegram/types/results/stats-date-range-days/)

## Relationships

- Result family: [`StatsDateRangeDays`](/reference/telegram/types/results/stats-date-range-days/)
- Accepted by: [`stats.broadcastStats`](/reference/telegram/types/stats/broadcast-stats/), [`stats.megagroupStats`](/reference/telegram/types/stats/megagroup-stats/)

[Schema sources](/reference/telegram/#provenance)
