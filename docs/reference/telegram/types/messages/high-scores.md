---
title: "messages.highScores"
description: "Telegram type messages.highScores returning messages.HighScores."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.highScores"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9a3bfd99"
---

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

[`messages.HighScores`](/reference/telegram/types/results/messages-high-scores/)

## Relationships

- Result family: [`messages.HighScores`](/reference/telegram/types/results/messages-high-scores/)
- Returned by: [`messages.getGameHighScores()`](/reference/telegram/functions/messages/get-game-high-scores/), [`messages.getInlineGameHighScores()`](/reference/telegram/functions/messages/get-inline-game-high-scores/)

[Schema sources](/reference/telegram/#provenance)
