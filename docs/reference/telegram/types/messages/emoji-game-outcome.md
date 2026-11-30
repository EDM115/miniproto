---
title: "messages.emojiGameOutcome"
description: "Telegram type messages.emojiGameOutcome returning messages.EmojiGameOutcome."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.emojiGameOutcome"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 234
schema_source: "tdlib"
constructor_id: "0xda2ad647"
---

## Signature

```tl
messages.emojiGameOutcome#da2ad647 seed:bytes stake_ton_amount:long ton_amount:long = messages.EmojiGameOutcome;
```

## Result type

`messages.EmojiGameOutcome`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| seed | bytes | — | — |  |
| stake_ton_amount | long | — | — |  |
| ton_amount | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesEmojiGameOutcome
```

Public access: `miniproto.raw.types.MessagesEmojiGameOutcome`.

## Result family

[`messages.EmojiGameOutcome`](/reference/telegram/types/results/messages-emoji-game-outcome/)

## Relationships

- Result family: [`messages.EmojiGameOutcome`](/reference/telegram/types/results/messages-emoji-game-outcome/)
- Accepted by: [`messageMediaDice`](/reference/telegram/types/base/message-media-dice/)

[Schema sources](/reference/telegram/#provenance)
