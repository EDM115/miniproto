# messages.highScores

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/high-scores/

## Signature

```tl
messages.highScores#9a3bfd99 scores:Vector<HighScore> users:Vector<User> = messages.HighScores;
```

## Result type

`messages.HighScores`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| scores | Vector<HighScore> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesHighScores
```

Public access: `miniproto.raw.types.MessagesHighScores`.

## Result family

[`messages.HighScores`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-high-scores.md)

## Relationships

- Result family: [`messages.HighScores`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-high-scores.md)
- Returned by: [`messages.getGameHighScores()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-game-high-scores.md), [`messages.getInlineGameHighScores()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-inline-game-high-scores.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
