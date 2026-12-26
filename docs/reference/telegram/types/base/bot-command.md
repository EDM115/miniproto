---
title: "botCommand"
description: "Telegram type botCommand returning BotCommand."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "botCommand"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9852d6d2"
---

## Signature

```tl
botCommand#9852d6d2 flags:# ephemeral:flags.0?true command:string description:string = BotCommand;
```

## Result type

`BotCommand`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| ephemeral | flags.0?true | flags.0 | — |  |
| command | string | — | — |  |
| description | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| ephemeral | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotCommand
```

Public access: `miniproto.raw.types.BotCommand`.

## Result family

[`BotCommand`](/reference/telegram/types/results/bot-command/)

## Relationships

- Result family: [`BotCommand`](/reference/telegram/types/results/bot-command/)
- Accepted by: [`bots.setBotCommands()`](/reference/telegram/functions/bots/set-bot-commands/), [`botInfo`](/reference/telegram/types/base/bot-info/), [`updateBotCommands`](/reference/telegram/types/base/update-bot-commands/)
- Returned by: [`bots.getBotCommands()`](/reference/telegram/functions/bots/get-bot-commands/)

[Schema sources](/reference/telegram/#provenance)
