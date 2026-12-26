# attachMenuBot

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/attach-menu-bot/

## Signature

```tl
attachMenuBot#d90d8dfe flags:# inactive:flags.0?true has_settings:flags.1?true request_write_access:flags.2?true show_in_attach_menu:flags.3?true show_in_side_menu:flags.4?true side_menu_disclaimer_needed:flags.5?true bot_id:long short_name:string peer_types:flags.3?Vector<AttachMenuPeerType> icons:Vector<AttachMenuBotIcon> = AttachMenuBot;
```

## Result type

`AttachMenuBot`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| inactive | flags.0?true | flags.0 | — |  |
| has_settings | flags.1?true | flags.1 | — |  |
| request_write_access | flags.2?true | flags.2 | — |  |
| show_in_attach_menu | flags.3?true | flags.3 | — |  |
| show_in_side_menu | flags.4?true | flags.4 | — |  |
| side_menu_disclaimer_needed | flags.5?true | flags.5 | — |  |
| bot_id | long | — | — |  |
| short_name | string | — | — |  |
| peer_types | flags.3?Vector<AttachMenuPeerType> | flags.3 | — |  |
| icons | Vector<AttachMenuBotIcon> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| inactive | 0 | Controlled by `flags`; present when this bit is set. |
| has_settings | 1 | Controlled by `flags`; present when this bit is set. |
| request_write_access | 2 | Controlled by `flags`; present when this bit is set. |
| show_in_attach_menu | 3 | Controlled by `flags`; present when this bit is set. |
| show_in_side_menu | 4 | Controlled by `flags`; present when this bit is set. |
| side_menu_disclaimer_needed | 5 | Controlled by `flags`; present when this bit is set. |
| peer_types | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AttachMenuBot
```

Public access: `miniproto.raw.types.AttachMenuBot`.

## Result family

[`AttachMenuBot`](https://edm115.github.io/miniproto/reference/telegram/types/results/attach-menu-bot.md)

## Relationships

- Result family: [`AttachMenuBot`](https://edm115.github.io/miniproto/reference/telegram/types/results/attach-menu-bot.md)
- Accepted by: [`attachMenuBots`](https://edm115.github.io/miniproto/reference/telegram/types/base/attach-menu-bots.md), [`attachMenuBotsBot`](https://edm115.github.io/miniproto/reference/telegram/types/base/attach-menu-bots-bot.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
