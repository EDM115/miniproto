# availableEffect

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/available-effect/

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

[`AvailableEffect`](https://edm115.github.io/miniproto/reference/telegram/types/results/available-effect.md)

## Relationships

- Result family: [`AvailableEffect`](https://edm115.github.io/miniproto/reference/telegram/types/results/available-effect.md)
- Accepted by: [`messages.availableEffects`](https://edm115.github.io/miniproto/reference/telegram/types/messages/available-effects.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
