---
title: "messages.widgetPublicData"
description: "Telegram type messages.widgetPublicData returning messages.WidgetPublicData."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.widgetPublicData"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x04493bff"
---

## Signature

```tl
messages.widgetPublicData#04493bff hash:long data:string period:int = messages.WidgetPublicData;
```

## Result type

`messages.WidgetPublicData`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| data | string | — | — |  |
| period | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesWidgetPublicData
```

Public access: `miniproto.raw.types.MessagesWidgetPublicData`.

## Result family

[`messages.WidgetPublicData`](/reference/telegram/types/results/messages-widget-public-data/)

## Relationships

- Result family: [`messages.WidgetPublicData`](/reference/telegram/types/results/messages-widget-public-data/)
- Related constructors: [`messages.widgetPublicDataNotModified`](/reference/telegram/types/messages/widget-public-data-not-modified/)
- Returned by: [`bots.getProfileWidgetPublicData()`](/reference/telegram/functions/bots/get-profile-widget-public-data/), [`messages.getWidgetPublicData()`](/reference/telegram/functions/messages/get-widget-public-data/)

[Schema sources](/reference/telegram/#provenance)
