# statsGroupTopAdmin

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/stats-group-top-admin/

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

[`StatsGroupTopAdmin`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-group-top-admin.md)

## Relationships

- Result family: [`StatsGroupTopAdmin`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-group-top-admin.md)
- Accepted by: [`stats.megagroupStats`](https://edm115.github.io/miniproto/reference/telegram/types/stats/megagroup-stats.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
