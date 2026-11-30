---
title: "starsRating"
description: "Telegram type starsRating returning StarsRating."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starsRating"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x1b0e4f07"
---

## Signature

```tl
starsRating#1b0e4f07 flags:# level:int current_level_stars:long stars:long next_level_stars:flags.0?long = StarsRating;
```

## Result type

`StarsRating`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| level | int | — | — |  |
| current_level_stars | long | — | — |  |
| stars | long | — | — |  |
| next_level_stars | flags.0?long | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_level_stars | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarsRating
```

Public access: `miniproto.raw.types.StarsRating`.

## Result family

[`StarsRating`](/reference/telegram/types/results/stars-rating/)

## Relationships

- Result family: [`StarsRating`](/reference/telegram/types/results/stars-rating/)
- Accepted by: [`userFull`](/reference/telegram/types/base/user-full/)

[Schema sources](/reference/telegram/#provenance)
