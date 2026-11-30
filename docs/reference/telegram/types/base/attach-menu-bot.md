---
title: "attachMenuBot"
description: "Telegram type attachMenuBot returning AttachMenuBot."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "attachMenuBot"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xd90d8dfe"
---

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

[`AttachMenuBot`](/reference/telegram/types/results/attach-menu-bot/)

## Relationships

- Result family: [`AttachMenuBot`](/reference/telegram/types/results/attach-menu-bot/)
- Accepted by: [`attachMenuBots`](/reference/telegram/types/base/attach-menu-bots/), [`attachMenuBotsBot`](/reference/telegram/types/base/attach-menu-bots-bot/)

[Schema sources](/reference/telegram/#provenance)
