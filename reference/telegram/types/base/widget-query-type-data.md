# widgetQueryTypeData

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/widget-query-type-data/

## Signature

```tl
widgetQueryTypeData#16d8cf0b flags:# with_wallet:flags.0?true = WidgetQueryType;
```

## Result type

`WidgetQueryType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| with_wallet | flags.0?true | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| with_wallet | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WidgetQueryTypeData
```

Public access: `miniproto.raw.types.WidgetQueryTypeData`.

## Result family

[`WidgetQueryType`](https://edm115.github.io/miniproto/reference/telegram/types/results/widget-query-type.md)

## Relationships

- Result family: [`WidgetQueryType`](https://edm115.github.io/miniproto/reference/telegram/types/results/widget-query-type.md)
- Related constructors: [`widgetQueryTypeSentTransaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/widget-query-type-sent-transaction.md), [`widgetQueryTypeSignData`](https://edm115.github.io/miniproto/reference/telegram/types/base/widget-query-type-sign-data.md)
- Accepted by: [`bots.getProfileWidgetQueryAnswer()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-profile-widget-query-answer.md), [`messages.getBotWidgetQueryAnswer()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-bot-widget-query-answer.md), [`updateBotProfileWidgetQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-profile-widget-query.md), [`updateBotWidgetCopyQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-widget-copy-query.md), [`updateBotWidgetQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-widget-query.md), [`updateInlineBotWidgetQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-inline-bot-widget-query.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
