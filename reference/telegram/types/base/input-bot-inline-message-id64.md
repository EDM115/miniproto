# inputBotInlineMessageID64

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-id64/

## Signature

```tl
inputBotInlineMessageID64#b6d915d7 dc_id:int owner_id:long id:int access_hash:long = InputBotInlineMessageID;
```

## Result type

`InputBotInlineMessageID`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| dc_id | int | — | — |  |
| owner_id | long | — | — |  |
| id | int | — | — |  |
| access_hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputBotInlineMessageID64
```

Public access: `miniproto.raw.types.InputBotInlineMessageID64`.

## Result family

[`InputBotInlineMessageID`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-inline-message-id.md)

## Relationships

- Result family: [`InputBotInlineMessageID`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-inline-message-id.md)
- Related constructors: [`inputBotInlineMessageID`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-id.md)
- Accepted by: [`messages.editInlineBotMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-inline-bot-message.md), [`messages.editInlineBotMessageWidgetData()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-inline-bot-message-widget-data.md), [`messages.getInlineGameHighScores()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-inline-game-high-scores.md), [`messages.setInlineGameScore()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-inline-game-score.md), [`updateBotInlineSend`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-inline-send.md), [`updateInlineBotCallbackQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-inline-bot-callback-query.md), [`updateInlineBotWidgetQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-inline-bot-widget-query.md), [`webViewMessageSent`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-view-message-sent.md)
- Returned by: [`messages.setBotGuestChatResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-bot-guest-chat-result.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
