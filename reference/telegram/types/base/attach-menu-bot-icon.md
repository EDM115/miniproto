# attachMenuBotIcon

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/attach-menu-bot-icon/

## Signature

```tl
attachMenuBotIcon#b2a7386b flags:# name:string icon:Document colors:flags.0?Vector<AttachMenuBotIconColor> = AttachMenuBotIcon;
```

## Result type

`AttachMenuBotIcon`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| name | string | — | — |  |
| icon | Document | — | — |  |
| colors | flags.0?Vector<AttachMenuBotIconColor> | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| colors | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AttachMenuBotIcon
```

Public access: `miniproto.raw.types.AttachMenuBotIcon`.

## Result family

[`AttachMenuBotIcon`](https://edm115.github.io/miniproto/reference/telegram/types/results/attach-menu-bot-icon.md)

## Relationships

- Result family: [`AttachMenuBotIcon`](https://edm115.github.io/miniproto/reference/telegram/types/results/attach-menu-bot-icon.md)
- Accepted by: [`attachMenuBot`](https://edm115.github.io/miniproto/reference/telegram/types/base/attach-menu-bot.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
