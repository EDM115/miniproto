# widgetQueryTypeSentTransaction

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/widget-query-type-sent-transaction/

## Signature

```tl
widgetQueryTypeSentTransaction#ff3b33b4 wallet:UserWallet msg_hash:string = WidgetQueryType;
```

## Result type

`WidgetQueryType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| wallet | UserWallet | — | — |  |
| msg_hash | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import WidgetQueryTypeSentTransaction
```

Public access: `miniproto.raw.types.WidgetQueryTypeSentTransaction`.

## Result family

[`WidgetQueryType`](https://edm115.github.io/miniproto/reference/telegram/types/results/widget-query-type.md)

## Relationships

- Result family: [`WidgetQueryType`](https://edm115.github.io/miniproto/reference/telegram/types/results/widget-query-type.md)
- Related constructors: [`widgetQueryTypeData`](https://edm115.github.io/miniproto/reference/telegram/types/base/widget-query-type-data.md), [`widgetQueryTypeSignData`](https://edm115.github.io/miniproto/reference/telegram/types/base/widget-query-type-sign-data.md)
- Accepted by: [`bots.getProfileWidgetQueryAnswer()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-profile-widget-query-answer.md), [`messages.getBotWidgetQueryAnswer()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-bot-widget-query-answer.md), [`updateBotProfileWidgetQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-profile-widget-query.md), [`updateBotWidgetCopyQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-widget-copy-query.md), [`updateBotWidgetQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-widget-query.md), [`updateInlineBotWidgetQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-inline-bot-widget-query.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
