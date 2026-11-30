---
title: "attachMenuBotIcon"
description: "Telegram type attachMenuBotIcon returning AttachMenuBotIcon."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "attachMenuBotIcon"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xb2a7386b"
---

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

[`AttachMenuBotIcon`](/reference/telegram/types/results/attach-menu-bot-icon/)

## Relationships

- Result family: [`AttachMenuBotIcon`](/reference/telegram/types/results/attach-menu-bot-icon/)
- Accepted by: [`attachMenuBot`](/reference/telegram/types/base/attach-menu-bot/)

[Schema sources](/reference/telegram/#provenance)
