# storyViewPublicForward

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/story-view-public-forward/

## Signature

```tl
storyViewPublicForward#9083670b flags:# blocked:flags.0?true blocked_my_stories_from:flags.1?true message:Message = StoryView;
```

## Result type

`StoryView`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| blocked | flags.0?true | flags.0 | — |  |
| blocked_my_stories_from | flags.1?true | flags.1 | — |  |
| message | Message | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| blocked | 0 | Controlled by `flags`; present when this bit is set. |
| blocked_my_stories_from | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoryViewPublicForward
```

Public access: `miniproto.raw.types.StoryViewPublicForward`.

## Result family

[`StoryView`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-view.md)

## Relationships

- Result family: [`StoryView`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-view.md)
- Related constructors: [`storyView`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-view.md), [`storyViewPublicRepost`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-view-public-repost.md)
- Accepted by: [`stories.storyViewsList`](https://edm115.github.io/miniproto/reference/telegram/types/stories/story-views-list.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
