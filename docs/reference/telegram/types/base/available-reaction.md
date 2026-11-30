---
title: "availableReaction"
description: "Telegram type availableReaction returning AvailableReaction."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "availableReaction"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xc077ec01"
---

## Signature

```tl
availableReaction#c077ec01 flags:# inactive:flags.0?true premium:flags.2?true reaction:string title:string static_icon:Document appear_animation:Document select_animation:Document activate_animation:Document effect_animation:Document around_animation:flags.1?Document center_icon:flags.1?Document = AvailableReaction;
```

## Result type

`AvailableReaction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| inactive | flags.0?true | flags.0 | — |  |
| premium | flags.2?true | flags.2 | — |  |
| reaction | string | — | — |  |
| title | string | — | — |  |
| static_icon | Document | — | — |  |
| appear_animation | Document | — | — |  |
| select_animation | Document | — | — |  |
| activate_animation | Document | — | — |  |
| effect_animation | Document | — | — |  |
| around_animation | flags.1?Document | flags.1 | — |  |
| center_icon | flags.1?Document | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| inactive | 0 | Controlled by `flags`; present when this bit is set. |
| premium | 2 | Controlled by `flags`; present when this bit is set. |
| around_animation | 1 | Controlled by `flags`; present when this bit is set. |
| center_icon | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AvailableReaction
```

Public access: `miniproto.raw.types.AvailableReaction`.

## Result family

[`AvailableReaction`](/reference/telegram/types/results/available-reaction/)

## Relationships

- Result family: [`AvailableReaction`](/reference/telegram/types/results/available-reaction/)
- Accepted by: [`messages.availableReactions`](/reference/telegram/types/messages/available-reactions/)

[Schema sources](/reference/telegram/#provenance)
