---
title: "messages.widgetPublicDataNotModified"
description: "Telegram type messages.widgetPublicDataNotModified returning messages.WidgetPublicData."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.widgetPublicDataNotModified"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb9196e57"
---

## Signature

```tl
messages.widgetPublicDataNotModified#b9196e57 period:int = messages.WidgetPublicData;
```

## Result type

`messages.WidgetPublicData`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| period | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesWidgetPublicDataNotModified
```

Public access: `miniproto.raw.types.MessagesWidgetPublicDataNotModified`.

## Result family

[`messages.WidgetPublicData`](/reference/telegram/types/results/messages-widget-public-data/)

## Relationships

- Result family: [`messages.WidgetPublicData`](/reference/telegram/types/results/messages-widget-public-data/)
- Related constructors: [`messages.widgetPublicData`](/reference/telegram/types/messages/widget-public-data/)
- Returned by: [`bots.getProfileWidgetPublicData()`](/reference/telegram/functions/bots/get-profile-widget-public-data/), [`messages.getWidgetPublicData()`](/reference/telegram/functions/messages/get-widget-public-data/)

[Schema sources](/reference/telegram/#provenance)
