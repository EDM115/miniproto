---
title: "botCommandScopeChatAdmins"
description: "Telegram type botCommandScopeChatAdmins returning BotCommandScope."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "botCommandScopeChatAdmins"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb9aa606a"
---

## Signature

```tl
botCommandScopeChatAdmins#b9aa606a = BotCommandScope;
```

## Result type

`BotCommandScope`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import BotCommandScopeChatAdmins
```

Public access: `miniproto.raw.types.BotCommandScopeChatAdmins`.

## Result family

[`BotCommandScope`](/reference/telegram/types/results/bot-command-scope/)

## Relationships

- Result family: [`BotCommandScope`](/reference/telegram/types/results/bot-command-scope/)
- Related constructors: [`botCommandScopeChats`](/reference/telegram/types/base/bot-command-scope-chats/), [`botCommandScopeDefault`](/reference/telegram/types/base/bot-command-scope-default/), [`botCommandScopePeer`](/reference/telegram/types/base/bot-command-scope-peer/), [`botCommandScopePeerAdmins`](/reference/telegram/types/base/bot-command-scope-peer-admins/), [`botCommandScopePeerUser`](/reference/telegram/types/base/bot-command-scope-peer-user/), [`botCommandScopeUsers`](/reference/telegram/types/base/bot-command-scope-users/)
- Accepted by: [`bots.getBotCommands()`](/reference/telegram/functions/bots/get-bot-commands/), [`bots.resetBotCommands()`](/reference/telegram/functions/bots/reset-bot-commands/), [`bots.setBotCommands()`](/reference/telegram/functions/bots/set-bot-commands/)

[Schema sources](/reference/telegram/#provenance)
