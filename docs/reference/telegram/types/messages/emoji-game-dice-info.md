---
title: "messages.emojiGameDiceInfo"
description: "Telegram type messages.emojiGameDiceInfo returning messages.EmojiGameInfo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.emojiGameDiceInfo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x44e56023"
---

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

[`messages.EmojiGameInfo`](/reference/telegram/types/results/messages-emoji-game-info/)

## Relationships

- Result family: [`messages.EmojiGameInfo`](/reference/telegram/types/results/messages-emoji-game-info/)
- Related constructors: [`messages.emojiGameUnavailable`](/reference/telegram/types/messages/emoji-game-unavailable/)
- Accepted by: [`updateEmojiGameInfo`](/reference/telegram/types/base/update-emoji-game-info/)
- Returned by: [`messages.getEmojiGameInfo()`](/reference/telegram/functions/messages/get-emoji-game-info/)

[Schema sources](/reference/telegram/#provenance)
