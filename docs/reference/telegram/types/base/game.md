---
title: "game"
description: "Telegram type game returning Game."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "game"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xbdf9653b"
---

## Signature

```tl
game#bdf9653b flags:# id:long access_hash:long short_name:string title:string description:string photo:Photo document:flags.0?Document = Game;
```

## Result type

`Game`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| short_name | string | — | — |  |
| title | string | — | — |  |
| description | string | — | — |  |
| photo | Photo | — | — |  |
| document | flags.0?Document | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| document | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Game
```

Public access: `miniproto.raw.types.Game`.

## Result family

[`Game`](/reference/telegram/types/results/game/)

## Relationships

- Result family: [`Game`](/reference/telegram/types/results/game/)
- Accepted by: [`messageMediaGame`](/reference/telegram/types/base/message-media-game/)

[Schema sources](/reference/telegram/#provenance)
