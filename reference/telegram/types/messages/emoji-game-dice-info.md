# messages.emojiGameDiceInfo

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/emoji-game-dice-info/

## Signature

```tl
messages.emojiGameDiceInfo#44e56023 flags:# game_hash:string prev_stake:long current_streak:int params:Vector<int> plays_left:flags.0?int = messages.EmojiGameInfo;
```

## Result type

`messages.EmojiGameInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| game_hash | string | — | — |  |
| prev_stake | long | — | — |  |
| current_streak | int | — | — |  |
| params | Vector<int> | — | — |  |
| plays_left | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| plays_left | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesEmojiGameDiceInfo
```

Public access: `miniproto.raw.types.MessagesEmojiGameDiceInfo`.

## Result family

[`messages.EmojiGameInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-emoji-game-info.md)

## Relationships

- Result family: [`messages.EmojiGameInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-emoji-game-info.md)
- Related constructors: [`messages.emojiGameUnavailable`](https://edm115.github.io/miniproto/reference/telegram/types/messages/emoji-game-unavailable.md)
- Accepted by: [`updateEmojiGameInfo`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-emoji-game-info.md)
- Returned by: [`messages.getEmojiGameInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-emoji-game-info.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
