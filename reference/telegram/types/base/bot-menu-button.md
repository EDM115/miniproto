# botMenuButton

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/bot-menu-button/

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

[`BotMenuButton`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-menu-button.md)

## Relationships

- Result family: [`BotMenuButton`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-menu-button.md)
- Related constructors: [`botMenuButtonCommands`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-menu-button-commands.md), [`botMenuButtonDefault`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-menu-button-default.md)
- Accepted by: [`bots.setBotMenuButton()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-bot-menu-button.md), [`botInfo`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-info.md), [`updateBotMenuButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-menu-button.md)
- Returned by: [`bots.getBotMenuButton()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-bot-menu-button.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
