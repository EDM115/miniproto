---
title: "highScore"
description: "Telegram type highScore returning HighScore."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "highScore"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x73a379eb"
---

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

[`HighScore`](/reference/telegram/types/results/high-score/)

## Relationships

- Result family: [`HighScore`](/reference/telegram/types/results/high-score/)
- Accepted by: [`messages.highScores`](/reference/telegram/types/messages/high-scores/)

[Schema sources](/reference/telegram/#provenance)
