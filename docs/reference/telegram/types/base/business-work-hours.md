---
title: "businessWorkHours"
description: "Telegram type businessWorkHours returning BusinessWorkHours."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "businessWorkHours"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8c92b098"
---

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

[`BusinessWorkHours`](/reference/telegram/types/results/business-work-hours/)

## Relationships

- Result family: [`BusinessWorkHours`](/reference/telegram/types/results/business-work-hours/)
- Accepted by: [`account.updateBusinessWorkHours()`](/reference/telegram/functions/account/update-business-work-hours/), [`userFull`](/reference/telegram/types/base/user-full/)

[Schema sources](/reference/telegram/#provenance)
