---
title: "businessWeeklyOpen"
description: "Telegram type businessWeeklyOpen returning BusinessWeeklyOpen."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "businessWeeklyOpen"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x120b1ab9"
---

## Signature

```tl
businessWeeklyOpen#120b1ab9 start_minute:int end_minute:int = BusinessWeeklyOpen;
```

## Result type

`BusinessWeeklyOpen`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| start_minute | int | — | — |  |
| end_minute | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import BusinessWeeklyOpen
```

Public access: `miniproto.raw.types.BusinessWeeklyOpen`.

## Result family

[`BusinessWeeklyOpen`](/reference/telegram/types/results/business-weekly-open/)

## Relationships

- Result family: [`BusinessWeeklyOpen`](/reference/telegram/types/results/business-weekly-open/)
- Accepted by: [`businessWorkHours`](/reference/telegram/types/base/business-work-hours/)

[Schema sources](/reference/telegram/#provenance)
