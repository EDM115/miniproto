# inputMessageReadMetric

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-message-read-metric/

## Signature

```tl
inputMessageReadMetric#ea8fc40d msg_id:int view_id:long time_in_view_ms:int active_time_in_view_ms:int height_to_viewport_ratio_permille:int seen_range_ratio_permille:int flags:# recommendation_id:flags.0?long recommendation_rank:flags.1?int recommendation_role:flags.2?string surface:flags.3?string event_time:flags.4?int = InputMessageReadMetric;
```

## Result type

`InputMessageReadMetric`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| msg_id | int | — | — |  |
| view_id | long | — | — |  |
| time_in_view_ms | int | — | — |  |
| active_time_in_view_ms | int | — | — |  |
| height_to_viewport_ratio_permille | int | — | — |  |
| seen_range_ratio_permille | int | — | — |  |
| flags | # | flag word | — |  |
| recommendation_id | flags.0?long | flags.0 | — |  |
| recommendation_rank | flags.1?int | flags.1 | — |  |
| recommendation_role | flags.2?string | flags.2 | — |  |
| surface | flags.3?string | flags.3 | — |  |
| event_time | flags.4?int | flags.4 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| recommendation_id | 0 | Controlled by `flags`; present when this bit is set. |
| recommendation_rank | 1 | Controlled by `flags`; present when this bit is set. |
| recommendation_role | 2 | Controlled by `flags`; present when this bit is set. |
| surface | 3 | Controlled by `flags`; present when this bit is set. |
| event_time | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputMessageReadMetric
```

Public access: `miniproto.raw.types.InputMessageReadMetric`.

## Result family

[`InputMessageReadMetric`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-message-read-metric.md)

## Relationships

- Result family: [`InputMessageReadMetric`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-message-read-metric.md)
- Accepted by: [`messages.reportReadMetrics()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/report-read-metrics.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
