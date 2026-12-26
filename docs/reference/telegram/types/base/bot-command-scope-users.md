---
title: "botCommandScopeUsers"
description: "Telegram type botCommandScopeUsers returning BotCommandScope."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "botCommandScopeUsers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3c4f04d8"
---

## Signature

```tl
botCommandScopeUsers#3c4f04d8 = BotCommandScope;
```

## Result type

`BotCommandScope`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import BotCommandScopeUsers
```

Public access: `miniproto.raw.types.BotCommandScopeUsers`.

## Result family

[`BotCommandScope`](/reference/telegram/types/results/bot-command-scope/)

## Relationships

- Result family: [`BotCommandScope`](/reference/telegram/types/results/bot-command-scope/)
- Related constructors: [`botCommandScopeChatAdmins`](/reference/telegram/types/base/bot-command-scope-chat-admins/), [`botCommandScopeChats`](/reference/telegram/types/base/bot-command-scope-chats/), [`botCommandScopeDefault`](/reference/telegram/types/base/bot-command-scope-default/), [`botCommandScopePeer`](/reference/telegram/types/base/bot-command-scope-peer/), [`botCommandScopePeerAdmins`](/reference/telegram/types/base/bot-command-scope-peer-admins/), [`botCommandScopePeerUser`](/reference/telegram/types/base/bot-command-scope-peer-user/)
- Accepted by: [`bots.getBotCommands()`](/reference/telegram/functions/bots/get-bot-commands/), [`bots.resetBotCommands()`](/reference/telegram/functions/bots/reset-bot-commands/), [`bots.setBotCommands()`](/reference/telegram/functions/bots/set-bot-commands/)

[Schema sources](/reference/telegram/#provenance)
