---
title: "availableEffect"
description: "Telegram type availableEffect returning AvailableEffect."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "availableEffect"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x93c3e27e"
---

## Signature

```tl
availableEffect#93c3e27e flags:# premium_required:flags.2?true id:long emoticon:string static_icon_id:flags.0?long effect_sticker_id:long effect_animation_id:flags.1?long = AvailableEffect;
```

## Result type

`AvailableEffect`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| premium_required | flags.2?true | flags.2 | — |  |
| id | long | — | — |  |
| emoticon | string | — | — |  |
| static_icon_id | flags.0?long | flags.0 | — |  |
| effect_sticker_id | long | — | — |  |
| effect_animation_id | flags.1?long | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| premium_required | 2 | Controlled by `flags`; present when this bit is set. |
| static_icon_id | 0 | Controlled by `flags`; present when this bit is set. |
| effect_animation_id | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AvailableEffect
```

Public access: `miniproto.raw.types.AvailableEffect`.

## Result family

[`AvailableEffect`](/reference/telegram/types/results/available-effect/)

## Relationships

- Result family: [`AvailableEffect`](/reference/telegram/types/results/available-effect/)
- Accepted by: [`messages.availableEffects`](/reference/telegram/types/messages/available-effects/)

[Schema sources](/reference/telegram/#provenance)
