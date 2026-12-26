# game

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/game/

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

[`Game`](https://edm115.github.io/miniproto/reference/telegram/types/results/game.md)

## Relationships

- Result family: [`Game`](https://edm115.github.io/miniproto/reference/telegram/types/results/game.md)
- Accepted by: [`messageMediaGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-game.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
