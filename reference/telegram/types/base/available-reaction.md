# availableReaction

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/available-reaction/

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

[`AvailableReaction`](https://edm115.github.io/miniproto/reference/telegram/types/results/available-reaction.md)

## Relationships

- Result family: [`AvailableReaction`](https://edm115.github.io/miniproto/reference/telegram/types/results/available-reaction.md)
- Accepted by: [`messages.availableReactions`](https://edm115.github.io/miniproto/reference/telegram/types/messages/available-reactions.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
