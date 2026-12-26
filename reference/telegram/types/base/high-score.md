# highScore

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/high-score/

## Signature

```tl
highScore#73a379eb pos:int user_id:long score:int = HighScore;
```

## Result type

`HighScore`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| pos | int | — | — |  |
| user_id | long | — | — |  |
| score | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import HighScore
```

Public access: `miniproto.raw.types.HighScore`.

## Result family

[`HighScore`](https://edm115.github.io/miniproto/reference/telegram/types/results/high-score.md)

## Relationships

- Result family: [`HighScore`](https://edm115.github.io/miniproto/reference/telegram/types/results/high-score.md)
- Accepted by: [`messages.highScores`](https://edm115.github.io/miniproto/reference/telegram/types/messages/high-scores.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
