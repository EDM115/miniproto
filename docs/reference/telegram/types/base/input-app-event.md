---
title: "inputAppEvent"
description: "Telegram type inputAppEvent returning InputAppEvent."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputAppEvent"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x1d1b1245"
---

## Signature

```tl
inputAppEvent#1d1b1245 time:double type:string peer:long data:JSONValue = InputAppEvent;
```

## Result type

`InputAppEvent`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| time | double | — | — |  |
| type | string | — | — |  |
| peer | long | — | — |  |
| data | JSONValue | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputAppEvent
```

Public access: `miniproto.raw.types.InputAppEvent`.

## Result family

[`InputAppEvent`](/reference/telegram/types/results/input-app-event/)

## Relationships

- Result family: [`InputAppEvent`](/reference/telegram/types/results/input-app-event/)
- Accepted by: [`help.saveAppLog()`](/reference/telegram/functions/help/save-app-log/)

[Schema sources](/reference/telegram/#provenance)
