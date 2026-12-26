---
title: "botMenuButtonDefault"
description: "Telegram type botMenuButtonDefault returning BotMenuButton."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "botMenuButtonDefault"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x7533a588"
---

## Signature

```tl
botMenuButtonDefault#7533a588 = BotMenuButton;
```

## Result type

`BotMenuButton`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import BotMenuButtonDefault
```

Public access: `miniproto.raw.types.BotMenuButtonDefault`.

## Result family

[`BotMenuButton`](/reference/telegram/types/results/bot-menu-button/)

## Relationships

- Result family: [`BotMenuButton`](/reference/telegram/types/results/bot-menu-button/)
- Related constructors: [`botMenuButton`](/reference/telegram/types/base/bot-menu-button/), [`botMenuButtonCommands`](/reference/telegram/types/base/bot-menu-button-commands/)
- Accepted by: [`bots.setBotMenuButton()`](/reference/telegram/functions/bots/set-bot-menu-button/), [`botInfo`](/reference/telegram/types/base/bot-info/), [`updateBotMenuButton`](/reference/telegram/types/base/update-bot-menu-button/)
- Returned by: [`bots.getBotMenuButton()`](/reference/telegram/functions/bots/get-bot-menu-button/)

[Schema sources](/reference/telegram/#provenance)
