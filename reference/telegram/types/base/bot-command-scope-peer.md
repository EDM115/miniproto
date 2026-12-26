# botCommandScopePeer

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/bot-command-scope-peer/

## Signature

```tl
botCommandScopePeer#db9d897d peer:InputPeer = BotCommandScope;
```

## Result type

`BotCommandScope`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | InputPeer | — | — |  |

## Python binding

```python
from miniproto.raw.types import BotCommandScopePeer
```

Public access: `miniproto.raw.types.BotCommandScopePeer`.

## Result family

[`BotCommandScope`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-command-scope.md)

## Relationships

- Result family: [`BotCommandScope`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-command-scope.md)
- Related constructors: [`botCommandScopeChatAdmins`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-command-scope-chat-admins.md), [`botCommandScopeChats`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-command-scope-chats.md), [`botCommandScopeDefault`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-command-scope-default.md), [`botCommandScopePeerAdmins`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-command-scope-peer-admins.md), [`botCommandScopePeerUser`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-command-scope-peer-user.md), [`botCommandScopeUsers`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-command-scope-users.md)
- Accepted by: [`bots.getBotCommands()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-bot-commands.md), [`bots.resetBotCommands()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/reset-bot-commands.md), [`bots.setBotCommands()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-bot-commands.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
