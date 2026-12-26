# botCommand

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/bot-command/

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

[`BotCommand`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-command.md)

## Relationships

- Result family: [`BotCommand`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-command.md)
- Accepted by: [`bots.setBotCommands()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-bot-commands.md), [`botInfo`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-info.md), [`updateBotCommands`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-commands.md)
- Returned by: [`bots.getBotCommands()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-bot-commands.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
