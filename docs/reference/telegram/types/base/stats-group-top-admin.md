---
title: "statsGroupTopAdmin"
description: "Telegram type statsGroupTopAdmin returning StatsGroupTopAdmin."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "statsGroupTopAdmin"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xd7584c87"
---

## Signature

```tl
statsGroupTopAdmin#d7584c87 user_id:long deleted:int kicked:int banned:int = StatsGroupTopAdmin;
```

## Result type

`StatsGroupTopAdmin`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| user_id | long | — | — |  |
| deleted | int | — | — |  |
| kicked | int | — | — |  |
| banned | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import StatsGroupTopAdmin
```

Public access: `miniproto.raw.types.StatsGroupTopAdmin`.

## Result family

[`StatsGroupTopAdmin`](/reference/telegram/types/results/stats-group-top-admin/)

## Relationships

- Result family: [`StatsGroupTopAdmin`](/reference/telegram/types/results/stats-group-top-admin/)
- Accepted by: [`stats.megagroupStats`](/reference/telegram/types/stats/megagroup-stats/)

[Schema sources](/reference/telegram/#provenance)
