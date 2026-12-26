---
title: "stats.megagroupStats"
description: "Telegram type stats.megagroupStats returning stats.MegagroupStats."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stats.megagroupStats"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stats"
layer: 238
schema_source: "tdlib"
constructor_id: "0xef7ff916"
---

## Signature

```tl
stats.megagroupStats#ef7ff916 period:StatsDateRangeDays members:StatsAbsValueAndPrev messages:StatsAbsValueAndPrev viewers:StatsAbsValueAndPrev posters:StatsAbsValueAndPrev growth_graph:StatsGraph members_graph:StatsGraph new_members_by_source_graph:StatsGraph languages_graph:StatsGraph messages_graph:StatsGraph actions_graph:StatsGraph top_hours_graph:StatsGraph weekdays_graph:StatsGraph top_posters:Vector<StatsGroupTopPoster> top_admins:Vector<StatsGroupTopAdmin> top_inviters:Vector<StatsGroupTopInviter> users:Vector<User> = stats.MegagroupStats;
```

## Result type

`stats.MegagroupStats`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| period | StatsDateRangeDays | — | — |  |
| members | StatsAbsValueAndPrev | — | — |  |
| messages | StatsAbsValueAndPrev | — | — |  |
| viewers | StatsAbsValueAndPrev | — | — |  |
| posters | StatsAbsValueAndPrev | — | — |  |
| growth_graph | StatsGraph | — | — |  |
| members_graph | StatsGraph | — | — |  |
| new_members_by_source_graph | StatsGraph | — | — |  |
| languages_graph | StatsGraph | — | — |  |
| messages_graph | StatsGraph | — | — |  |
| actions_graph | StatsGraph | — | — |  |
| top_hours_graph | StatsGraph | — | — |  |
| weekdays_graph | StatsGraph | — | — |  |
| top_posters | Vector<StatsGroupTopPoster> | — | — |  |
| top_admins | Vector<StatsGroupTopAdmin> | — | — |  |
| top_inviters | Vector<StatsGroupTopInviter> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import StatsMegagroupStats
```

Public access: `miniproto.raw.types.StatsMegagroupStats`.

## Result family

[`stats.MegagroupStats`](/reference/telegram/types/results/stats-megagroup-stats/)

## Relationships

- Result family: [`stats.MegagroupStats`](/reference/telegram/types/results/stats-megagroup-stats/)
- Returned by: [`stats.getMegagroupStats()`](/reference/telegram/functions/stats/get-megagroup-stats/)

[Schema sources](/reference/telegram/#provenance)
