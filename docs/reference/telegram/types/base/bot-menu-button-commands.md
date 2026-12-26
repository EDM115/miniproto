---
title: "botMenuButtonCommands"
description: "Telegram type botMenuButtonCommands returning BotMenuButton."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "botMenuButtonCommands"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4258c205"
---

## Signature

```tl
botMenuButtonCommands#4258c205 = BotMenuButton;
```

## Result type

`BotMenuButton`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import BotMenuButtonCommands
```

Public access: `miniproto.raw.types.BotMenuButtonCommands`.

## Result family

[`BotMenuButton`](/reference/telegram/types/results/bot-menu-button/)

## Relationships

- Result family: [`BotMenuButton`](/reference/telegram/types/results/bot-menu-button/)
- Related constructors: [`botMenuButton`](/reference/telegram/types/base/bot-menu-button/), [`botMenuButtonDefault`](/reference/telegram/types/base/bot-menu-button-default/)
- Accepted by: [`bots.setBotMenuButton()`](/reference/telegram/functions/bots/set-bot-menu-button/), [`botInfo`](/reference/telegram/types/base/bot-info/), [`updateBotMenuButton`](/reference/telegram/types/base/update-bot-menu-button/)
- Returned by: [`bots.getBotMenuButton()`](/reference/telegram/functions/bots/get-bot-menu-button/)

[Schema sources](/reference/telegram/#provenance)
