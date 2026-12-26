# stats.megagroupStats

Source: https://edm115.github.io/miniproto/reference/telegram/types/stats/megagroup-stats/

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

[`stats.MegagroupStats`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-megagroup-stats.md)

## Relationships

- Result family: [`stats.MegagroupStats`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-megagroup-stats.md)
- Returned by: [`stats.getMegagroupStats()`](https://edm115.github.io/miniproto/reference/telegram/functions/stats/get-megagroup-stats.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
