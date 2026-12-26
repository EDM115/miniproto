# messages.setBotGuestChatResult()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-bot-guest-chat-result/

## Signature

```tl
messages.setBotGuestChatResult#b8f106e3 query_id:long result:InputBotInlineResult = InputBotInlineMessageID;
```

## Result type

`InputBotInlineMessageID`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| query_id | long | — | — |  |
| result | InputBotInlineResult | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesSetBotGuestChatResult
```

Public access: `miniproto.raw.functions.MessagesSetBotGuestChatResult`.

## Result family

[`InputBotInlineMessageID`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-inline-message-id.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`USER_BOT_REQUIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/user-bot-required.md) | This method can only be called by a bot. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 403 | [`USER_BOT_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/user-bot-invalid-403.md) | User accounts must provide the `bot` method parameter when calling this method. If there is no such method parameter, this method can only be invoked by bot accounts. |

## Accepted types

[`InputBotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-inline-result.md)
Known selected constructors: [`inputBotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result.md), [`inputBotInlineResultDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-document.md), [`inputBotInlineResultGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-game.md), [`inputBotInlineResultPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-photo.md)

## Returned types

[`InputBotInlineMessageID`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-inline-message-id.md)
Known selected constructors: [`inputBotInlineMessageID`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-id.md), [`inputBotInlineMessageID64`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-id64.md)

## Related methods

[`messages.editInlineBotMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-inline-bot-message.md), [`messages.editInlineBotMessageWidgetData()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-inline-bot-message-widget-data.md), [`messages.getInlineGameHighScores()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-inline-game-high-scores.md), [`messages.savePreparedInlineMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-prepared-inline-message.md), [`messages.sendWebViewResultMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-web-view-result-message.md), [`messages.setInlineBotResults()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-inline-bot-results.md), [`messages.setInlineGameScore()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-inline-game-score.md)

## Availability evidence

- bot only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
