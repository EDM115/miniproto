---
title: "statsGroupTopPoster"
description: "Telegram type statsGroupTopPoster returning StatsGroupTopPoster."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "statsGroupTopPoster"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x9d04af9b"
---

## Signature

```tl
statsGroupTopPoster#9d04af9b user_id:long messages:int avg_chars:int = StatsGroupTopPoster;
```

## Result type

`StatsGroupTopPoster`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| user_id | long | — | — |  |
| messages | int | — | — |  |
| avg_chars | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import StatsGroupTopPoster
```

Public access: `miniproto.raw.types.StatsGroupTopPoster`.

## Result family

[`StatsGroupTopPoster`](/reference/telegram/types/results/stats-group-top-poster/)

## Relationships

- Result family: [`StatsGroupTopPoster`](/reference/telegram/types/results/stats-group-top-poster/)
- Accepted by: [`stats.megagroupStats`](/reference/telegram/types/stats/megagroup-stats/)

[Schema sources](/reference/telegram/#provenance)
