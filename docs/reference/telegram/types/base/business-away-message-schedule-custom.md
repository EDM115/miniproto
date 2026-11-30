---
title: "businessAwayMessageScheduleCustom"
description: "Telegram type businessAwayMessageScheduleCustom returning BusinessAwayMessageSchedule."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "businessAwayMessageScheduleCustom"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xcc4d9ecc"
---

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

[`BusinessAwayMessageSchedule`](/reference/telegram/types/results/business-away-message-schedule/)

## Relationships

- Result family: [`BusinessAwayMessageSchedule`](/reference/telegram/types/results/business-away-message-schedule/)
- Related constructors: [`businessAwayMessageScheduleAlways`](/reference/telegram/types/base/business-away-message-schedule-always/), [`businessAwayMessageScheduleOutsideWorkHours`](/reference/telegram/types/base/business-away-message-schedule-outside-work-hours/)
- Accepted by: [`businessAwayMessage`](/reference/telegram/types/base/business-away-message/), [`inputBusinessAwayMessage`](/reference/telegram/types/base/input-business-away-message/)

[Schema sources](/reference/telegram/#provenance)
