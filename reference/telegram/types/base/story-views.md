# storyViews

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/story-views/

## Signature

```tl
storyViews#8d595cd6 flags:# has_viewers:flags.1?true views_count:int forwards_count:flags.2?int reactions:flags.3?Vector<ReactionCount> reactions_count:flags.4?int recent_viewers:flags.0?Vector<long> = StoryViews;
```

## Result type

`StoryViews`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| has_viewers | flags.1?true | flags.1 | — |  |
| views_count | int | — | — |  |
| forwards_count | flags.2?int | flags.2 | — |  |
| reactions | flags.3?Vector<ReactionCount> | flags.3 | — |  |
| reactions_count | flags.4?int | flags.4 | — |  |
| recent_viewers | flags.0?Vector<long> | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| has_viewers | 1 | Controlled by `flags`; present when this bit is set. |
| forwards_count | 2 | Controlled by `flags`; present when this bit is set. |
| reactions | 3 | Controlled by `flags`; present when this bit is set. |
| reactions_count | 4 | Controlled by `flags`; present when this bit is set. |
| recent_viewers | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoryViews
```

Public access: `miniproto.raw.types.StoryViews`.

## Result family

[`StoryViews`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-views.md)

## Relationships

- Result family: [`StoryViews`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-views.md)
- Accepted by: [`stories.storyViews`](https://edm115.github.io/miniproto/reference/telegram/types/stories/story-views.md), [`storyItem`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-item.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
