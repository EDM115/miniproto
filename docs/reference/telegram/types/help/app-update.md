---
title: "help.appUpdate"
description: "Telegram type help.appUpdate returning help.AppUpdate."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.appUpdate"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0xccbbce30"
---

## Signature

```tl
help.appUpdate#ccbbce30 flags:# can_not_skip:flags.0?true id:int version:string text:string entities:Vector<MessageEntity> document:flags.1?Document url:flags.2?string sticker:flags.3?Document = help.AppUpdate;
```

## Result type

`help.AppUpdate`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| can_not_skip | flags.0?true | flags.0 | — |  |
| id | int | — | — |  |
| version | string | — | — |  |
| text | string | — | — |  |
| entities | Vector<MessageEntity> | — | — |  |
| document | flags.1?Document | flags.1 | — |  |
| url | flags.2?string | flags.2 | — |  |
| sticker | flags.3?Document | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| can_not_skip | 0 | Controlled by `flags`; present when this bit is set. |
| document | 1 | Controlled by `flags`; present when this bit is set. |
| url | 2 | Controlled by `flags`; present when this bit is set. |
| sticker | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import HelpAppUpdate
```

Public access: `miniproto.raw.types.HelpAppUpdate`.

## Result family

[`help.AppUpdate`](/reference/telegram/types/results/help-app-update/)

## Relationships

- Result family: [`help.AppUpdate`](/reference/telegram/types/results/help-app-update/)
- Related constructors: [`help.noAppUpdate`](/reference/telegram/types/help/no-app-update/)
- Returned by: [`help.getAppUpdate()`](/reference/telegram/functions/help/get-app-update/)

[Schema sources](/reference/telegram/#provenance)
