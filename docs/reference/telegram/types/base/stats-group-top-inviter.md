---
title: "statsGroupTopInviter"
description: "Telegram type statsGroupTopInviter returning StatsGroupTopInviter."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "statsGroupTopInviter"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x535f779d"
---

## Signature

```tl
statsGroupTopInviter#535f779d user_id:long invitations:int = StatsGroupTopInviter;
```

## Result type

`StatsGroupTopInviter`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| user_id | long | — | — |  |
| invitations | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import StatsGroupTopInviter
```

Public access: `miniproto.raw.types.StatsGroupTopInviter`.

## Result family

[`StatsGroupTopInviter`](/reference/telegram/types/results/stats-group-top-inviter/)

## Relationships

- Result family: [`StatsGroupTopInviter`](/reference/telegram/types/results/stats-group-top-inviter/)
- Accepted by: [`stats.megagroupStats`](/reference/telegram/types/stats/megagroup-stats/)

[Schema sources](/reference/telegram/#provenance)
