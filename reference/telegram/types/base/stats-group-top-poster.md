# statsGroupTopPoster

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/stats-group-top-poster/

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

[`StatsGroupTopPoster`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-group-top-poster.md)

## Relationships

- Result family: [`StatsGroupTopPoster`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-group-top-poster.md)
- Accepted by: [`stats.megagroupStats`](https://edm115.github.io/miniproto/reference/telegram/types/stats/megagroup-stats.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
