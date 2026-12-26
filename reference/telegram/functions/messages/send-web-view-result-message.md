# messages.sendWebViewResultMessage()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-web-view-result-message/

## Signature

```tl
messages.sendWebViewResultMessage#0a4314f5 bot_query_id:string result:InputBotInlineResult = WebViewMessageSent;
```

## Result type

`WebViewMessageSent`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| bot_query_id | string | — | — |  |
| result | InputBotInlineResult | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesSendWebViewResultMessage
```

Public access: `miniproto.raw.functions.MessagesSendWebViewResultMessage`.

## Result family

[`WebViewMessageSent`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-view-message-sent.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`QUERY_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/query-id-invalid.md) | The query ID is invalid. |
| 400 | [`USER_BOT_REQUIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/user-bot-required.md) | This method can only be called by a bot. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputBotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-inline-result.md)
Known selected constructors: [`inputBotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result.md), [`inputBotInlineResultDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-document.md), [`inputBotInlineResultGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-game.md), [`inputBotInlineResultPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-photo.md)

## Returned types

[`WebViewMessageSent`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-view-message-sent.md)
Known selected constructors: [`webViewMessageSent`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-view-message-sent.md)

## Related methods

[`messages.savePreparedInlineMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-prepared-inline-message.md), [`messages.setBotGuestChatResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-bot-guest-chat-result.md), [`messages.setInlineBotResults()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-inline-bot-results.md)

## Availability evidence

- bot only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
