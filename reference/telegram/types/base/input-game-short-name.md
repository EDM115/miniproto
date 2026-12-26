# inputGameShortName

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-game-short-name/

## Signature

```tl
inputGameShortName#c331e80a bot_id:InputUser short_name:string = InputGame;
```

## Result type

`InputGame`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| bot_id | InputUser | — | — |  |
| short_name | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputGameShortName
```

Public access: `miniproto.raw.types.InputGameShortName`.

## Result family

[`InputGame`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-game.md)

## Relationships

- Result family: [`InputGame`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-game.md)
- Related constructors: [`inputGameID`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-game-id.md)
- Accepted by: [`inputMediaGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-game.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
