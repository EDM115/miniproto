---
title: "botCommandScopePeer"
description: "Telegram type botCommandScopePeer returning BotCommandScope."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "botCommandScopePeer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xdb9d897d"
---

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

[`BotCommandScope`](/reference/telegram/types/results/bot-command-scope/)

## Relationships

- Result family: [`BotCommandScope`](/reference/telegram/types/results/bot-command-scope/)
- Related constructors: [`botCommandScopeChatAdmins`](/reference/telegram/types/base/bot-command-scope-chat-admins/), [`botCommandScopeChats`](/reference/telegram/types/base/bot-command-scope-chats/), [`botCommandScopeDefault`](/reference/telegram/types/base/bot-command-scope-default/), [`botCommandScopePeerAdmins`](/reference/telegram/types/base/bot-command-scope-peer-admins/), [`botCommandScopePeerUser`](/reference/telegram/types/base/bot-command-scope-peer-user/), [`botCommandScopeUsers`](/reference/telegram/types/base/bot-command-scope-users/)
- Accepted by: [`bots.getBotCommands()`](/reference/telegram/functions/bots/get-bot-commands/), [`bots.resetBotCommands()`](/reference/telegram/functions/bots/reset-bot-commands/), [`bots.setBotCommands()`](/reference/telegram/functions/bots/set-bot-commands/)

[Schema sources](/reference/telegram/#provenance)
