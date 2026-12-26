# messages.widgetPublicData

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/widget-public-data/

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

[`messages.WidgetPublicData`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-widget-public-data.md)

## Relationships

- Result family: [`messages.WidgetPublicData`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-widget-public-data.md)
- Related constructors: [`messages.widgetPublicDataNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/widget-public-data-not-modified.md)
- Returned by: [`bots.getProfileWidgetPublicData()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-profile-widget-public-data.md), [`messages.getWidgetPublicData()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-widget-public-data.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
