# businessWorkHours

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/business-work-hours/

## Signature

```tl
businessWorkHours#8c92b098 flags:# open_now:flags.0?true timezone_id:string weekly_open:Vector<BusinessWeeklyOpen> = BusinessWorkHours;
```

## Result type

`BusinessWorkHours`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| open_now | flags.0?true | flags.0 | — |  |
| timezone_id | string | — | — |  |
| weekly_open | Vector<BusinessWeeklyOpen> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| open_now | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BusinessWorkHours
```

Public access: `miniproto.raw.types.BusinessWorkHours`.

## Result family

[`BusinessWorkHours`](https://edm115.github.io/miniproto/reference/telegram/types/results/business-work-hours.md)

## Relationships

- Result family: [`BusinessWorkHours`](https://edm115.github.io/miniproto/reference/telegram/types/results/business-work-hours.md)
- Accepted by: [`account.updateBusinessWorkHours()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-business-work-hours.md), [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
