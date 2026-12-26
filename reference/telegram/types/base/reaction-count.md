# reactionCount

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/reaction-count/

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

[`ReactionCount`](https://edm115.github.io/miniproto/reference/telegram/types/results/reaction-count.md)

## Relationships

- Result family: [`ReactionCount`](https://edm115.github.io/miniproto/reference/telegram/types/results/reaction-count.md)
- Accepted by: [`messageReactions`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-reactions.md), [`storyViews`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-views.md), [`updateBotMessageReactions`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-message-reactions.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
