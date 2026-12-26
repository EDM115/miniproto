# bots.getBotCommands()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-bot-commands/

## Signature

```tl
bots.getBotCommands#e34c0dd6 scope:BotCommandScope lang_code:string = Vector<BotCommand>;
```

## Result type

`Vector<BotCommand>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| scope | BotCommandScope | — | — |  |
| lang_code | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import BotsGetBotCommands
```

Public access: `miniproto.raw.functions.BotsGetBotCommands`.

## Result family

[`BotCommand`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-command.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`USER_BOT_REQUIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/user-bot-required.md) | This method can only be called by a bot. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`BotCommandScope`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-command-scope.md)
Known selected constructors: [`botCommandScopeChatAdmins`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-command-scope-chat-admins.md), [`botCommandScopeChats`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-command-scope-chats.md), [`botCommandScopeDefault`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-command-scope-default.md), [`botCommandScopePeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-command-scope-peer.md), [`botCommandScopePeerAdmins`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-command-scope-peer-admins.md), [`botCommandScopePeerUser`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-command-scope-peer-user.md), [`botCommandScopeUsers`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-command-scope-users.md)

## Returned types

[`BotCommand`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-command.md)
Known selected constructors: [`botCommand`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-command.md)

## Related methods

[`bots.resetBotCommands()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/reset-bot-commands.md), [`bots.setBotCommands()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-bot-commands.md)

## Availability evidence

- bot only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
