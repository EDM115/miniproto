---
title: "messages.emojiGameUnavailable"
description: "Telegram type messages.emojiGameUnavailable returning messages.EmojiGameInfo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.emojiGameUnavailable"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x59e65335"
---

## Signature

```tl
messages.emojiGameUnavailable#59e65335 = messages.EmojiGameInfo;
```

## Result type

`messages.EmojiGameInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import MessagesEmojiGameUnavailable
```

Public access: `miniproto.raw.types.MessagesEmojiGameUnavailable`.

## Result family

[`messages.EmojiGameInfo`](/reference/telegram/types/results/messages-emoji-game-info/)

## Relationships

- Result family: [`messages.EmojiGameInfo`](/reference/telegram/types/results/messages-emoji-game-info/)
- Related constructors: [`messages.emojiGameDiceInfo`](/reference/telegram/types/messages/emoji-game-dice-info/)
- Accepted by: [`updateEmojiGameInfo`](/reference/telegram/types/base/update-emoji-game-info/)
- Returned by: [`messages.getEmojiGameInfo()`](/reference/telegram/functions/messages/get-emoji-game-info/)

[Schema sources](/reference/telegram/#provenance)
