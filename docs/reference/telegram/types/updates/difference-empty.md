---
title: "updates.differenceEmpty"
description: "Telegram type updates.differenceEmpty returning updates.Difference."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "updates.differenceEmpty"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "updates"
layer: 238
schema_source: "tdlib"
constructor_id: "0x5d75a138"
---

## Signature

```tl
updates.differenceEmpty#5d75a138 date:int seq:int = updates.Difference;
```

## Result type

`updates.Difference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| date | int | — | — |  |
| seq | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import UpdatesDifferenceEmpty
```

Public access: `miniproto.raw.types.UpdatesDifferenceEmpty`.

## Result family

[`updates.Difference`](/reference/telegram/types/results/updates-difference/)

## Relationships

- Result family: [`updates.Difference`](/reference/telegram/types/results/updates-difference/)
- Related constructors: [`updates.difference`](/reference/telegram/types/updates/difference/), [`updates.differenceSlice`](/reference/telegram/types/updates/difference-slice/), [`updates.differenceTooLong`](/reference/telegram/types/updates/difference-too-long/)
- Returned by: [`updates.getDifference()`](/reference/telegram/functions/updates/get-difference/)

[Schema sources](/reference/telegram/#provenance)
