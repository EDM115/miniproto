# messages.getBotApp()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-bot-app/

## Signature

```tl
messages.getBotApp#34fdc5c3 app:InputBotApp hash:long = messages.BotApp;
```

## Result type

`messages.BotApp`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| app | InputBotApp | — | — |  |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetBotApp
```

Public access: `miniproto.raw.functions.MessagesGetBotApp`.

## Result family

[`messages.BotApp`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-bot-app.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BOT_APP_BOT_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/bot-app-bot-invalid.md) | The bot_id passed in the inputBotAppShortName constructor is invalid. |
| 400 | [`BOT_APP_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/bot-app-invalid.md) | The specified bot app is invalid. |
| 400 | [`BOT_APP_SHORTNAME_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/bot-app-shortname-invalid.md) | The specified bot app short name is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputBotApp`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-app.md)
Known selected constructors: [`inputBotAppID`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-app-id.md), [`inputBotAppShortName`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-app-short-name.md)

## Returned types

[`messages.BotApp`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-bot-app.md)
Known selected constructors: [`messages.botApp`](https://edm115.github.io/miniproto/reference/telegram/types/messages/bot-app.md)

## Related methods

[`messages.requestAppWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-app-web-view.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
