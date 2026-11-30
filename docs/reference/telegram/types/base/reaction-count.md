---
title: "reactionCount"
description: "Telegram type reactionCount returning ReactionCount."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "reactionCount"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xa3d1cb80"
---

## Signature

```tl
reactionCount#a3d1cb80 flags:# chosen_order:flags.0?int reaction:Reaction count:int = ReactionCount;
```

## Result type

`ReactionCount`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| chosen_order | flags.0?int | flags.0 | — |  |
| reaction | Reaction | — | — |  |
| count | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| chosen_order | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ReactionCount
```

Public access: `miniproto.raw.types.ReactionCount`.

## Result family

[`ReactionCount`](/reference/telegram/types/results/reaction-count/)

## Relationships

- Result family: [`ReactionCount`](/reference/telegram/types/results/reaction-count/)
- Accepted by: [`messageReactions`](/reference/telegram/types/base/message-reactions/), [`storyViews`](/reference/telegram/types/base/story-views/), [`updateBotMessageReactions`](/reference/telegram/types/base/update-bot-message-reactions/)

[Schema sources](/reference/telegram/#provenance)
