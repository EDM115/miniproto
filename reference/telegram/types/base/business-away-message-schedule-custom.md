# businessAwayMessageScheduleCustom

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/business-away-message-schedule-custom/

## Signature

```tl
businessAwayMessageScheduleCustom#cc4d9ecc start_date:int end_date:int = BusinessAwayMessageSchedule;
```

## Result type

`BusinessAwayMessageSchedule`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| start_date | int | — | — |  |
| end_date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import BusinessAwayMessageScheduleCustom
```

Public access: `miniproto.raw.types.BusinessAwayMessageScheduleCustom`.

## Result family

[`BusinessAwayMessageSchedule`](https://edm115.github.io/miniproto/reference/telegram/types/results/business-away-message-schedule.md)

## Relationships

- Result family: [`BusinessAwayMessageSchedule`](https://edm115.github.io/miniproto/reference/telegram/types/results/business-away-message-schedule.md)
- Related constructors: [`businessAwayMessageScheduleAlways`](https://edm115.github.io/miniproto/reference/telegram/types/base/business-away-message-schedule-always.md), [`businessAwayMessageScheduleOutsideWorkHours`](https://edm115.github.io/miniproto/reference/telegram/types/base/business-away-message-schedule-outside-work-hours.md)
- Accepted by: [`businessAwayMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/business-away-message.md), [`inputBusinessAwayMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-business-away-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
