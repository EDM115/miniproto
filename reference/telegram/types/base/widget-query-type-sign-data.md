# widgetQueryTypeSignData

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/widget-query-type-sign-data/

## Signature

```tl
widgetQueryTypeSignData#192047dc wallet:UserWallet sign_data:DataJSON = WidgetQueryType;
```

## Result type

`WidgetQueryType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| wallet | UserWallet | — | — |  |
| sign_data | DataJSON | — | — |  |

## Python binding

```python
from miniproto.raw.types import WidgetQueryTypeSignData
```

Public access: `miniproto.raw.types.WidgetQueryTypeSignData`.

## Result family

[`WidgetQueryType`](https://edm115.github.io/miniproto/reference/telegram/types/results/widget-query-type.md)

## Relationships

- Result family: [`WidgetQueryType`](https://edm115.github.io/miniproto/reference/telegram/types/results/widget-query-type.md)
- Related constructors: [`widgetQueryTypeData`](https://edm115.github.io/miniproto/reference/telegram/types/base/widget-query-type-data.md), [`widgetQueryTypeSentTransaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/widget-query-type-sent-transaction.md)
- Accepted by: [`bots.getProfileWidgetQueryAnswer()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-profile-widget-query-answer.md), [`messages.getBotWidgetQueryAnswer()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-bot-widget-query-answer.md), [`updateBotProfileWidgetQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-profile-widget-query.md), [`updateBotWidgetCopyQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-widget-copy-query.md), [`updateBotWidgetQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-widget-query.md), [`updateInlineBotWidgetQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-inline-bot-widget-query.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
