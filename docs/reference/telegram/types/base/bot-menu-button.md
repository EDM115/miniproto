---
title: "botMenuButton"
description: "Telegram type botMenuButton returning BotMenuButton."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "botMenuButton"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc7b57ce6"
---

## Signature

```tl
botMenuButton#c7b57ce6 text:string url:string = BotMenuButton;
```

## Result type

`BotMenuButton`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| text | string | — | — |  |
| url | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import BotMenuButton
```

Public access: `miniproto.raw.types.BotMenuButton`.

## Result family

[`BotMenuButton`](/reference/telegram/types/results/bot-menu-button/)

## Relationships

- Result family: [`BotMenuButton`](/reference/telegram/types/results/bot-menu-button/)
- Related constructors: [`botMenuButtonCommands`](/reference/telegram/types/base/bot-menu-button-commands/), [`botMenuButtonDefault`](/reference/telegram/types/base/bot-menu-button-default/)
- Accepted by: [`bots.setBotMenuButton()`](/reference/telegram/functions/bots/set-bot-menu-button/), [`botInfo`](/reference/telegram/types/base/bot-info/), [`updateBotMenuButton`](/reference/telegram/types/base/update-bot-menu-button/)
- Returned by: [`bots.getBotMenuButton()`](/reference/telegram/functions/bots/get-bot-menu-button/)

[Schema sources](/reference/telegram/#provenance)
