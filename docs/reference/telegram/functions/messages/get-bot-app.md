---
title: "messages.getBotApp"
description: "Telegram function messages.getBotApp() returning messages.BotApp."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getBotApp"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x34fdc5c3"
---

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

[`messages.BotApp`](/reference/telegram/types/results/messages-bot-app/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BOT_APP_BOT_INVALID`](/reference/telegram/errors/bot-app-bot-invalid/) | The bot_id passed in the inputBotAppShortName constructor is invalid. |
| 400 | [`BOT_APP_INVALID`](/reference/telegram/errors/bot-app-invalid/) | The specified bot app is invalid. |
| 400 | [`BOT_APP_SHORTNAME_INVALID`](/reference/telegram/errors/bot-app-shortname-invalid/) | The specified bot app short name is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputBotApp`](/reference/telegram/types/results/input-bot-app/)
Known selected constructors: [`inputBotAppID`](/reference/telegram/types/base/input-bot-app-id/), [`inputBotAppShortName`](/reference/telegram/types/base/input-bot-app-short-name/)

## Returned types

[`messages.BotApp`](/reference/telegram/types/results/messages-bot-app/)
Known selected constructors: [`messages.botApp`](/reference/telegram/types/messages/bot-app/)

## Related methods

[`messages.requestAppWebView()`](/reference/telegram/functions/messages/request-app-web-view/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
