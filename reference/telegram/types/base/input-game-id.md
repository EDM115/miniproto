# inputGameID

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-game-id/

## Signature

```tl
inputGameID#032c3e77 id:long access_hash:long = InputGame;
```

## Result type

`InputGame`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputGameID
```

Public access: `miniproto.raw.types.InputGameID`.

## Result family

[`InputGame`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-game.md)

## Relationships

- Result family: [`InputGame`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-game.md)
- Related constructors: [`inputGameShortName`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-game-short-name.md)
- Accepted by: [`inputMediaGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-game.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
