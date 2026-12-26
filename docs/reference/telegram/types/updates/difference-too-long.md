---
title: "updates.differenceTooLong"
description: "Telegram type updates.differenceTooLong returning updates.Difference."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "updates.differenceTooLong"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "updates"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4afe8f6d"
---

## Signature

```tl
updates.differenceTooLong#4afe8f6d pts:int = updates.Difference;
```

## Result type

`updates.Difference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| pts | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import UpdatesDifferenceTooLong
```

Public access: `miniproto.raw.types.UpdatesDifferenceTooLong`.

## Result family

[`updates.Difference`](/reference/telegram/types/results/updates-difference/)

## Relationships

- Result family: [`updates.Difference`](/reference/telegram/types/results/updates-difference/)
- Related constructors: [`updates.difference`](/reference/telegram/types/updates/difference/), [`updates.differenceEmpty`](/reference/telegram/types/updates/difference-empty/), [`updates.differenceSlice`](/reference/telegram/types/updates/difference-slice/)
- Returned by: [`updates.getDifference()`](/reference/telegram/functions/updates/get-difference/)

[Schema sources](/reference/telegram/#provenance)
