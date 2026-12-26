# storyView

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/story-view/

## Signature

```tl
storyView#b0bdeac5 flags:# blocked:flags.0?true blocked_my_stories_from:flags.1?true user_id:long date:int reaction:flags.2?Reaction = StoryView;
```

## Result type

`StoryView`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| blocked | flags.0?true | flags.0 | — |  |
| blocked_my_stories_from | flags.1?true | flags.1 | — |  |
| user_id | long | — | — |  |
| date | int | — | — |  |
| reaction | flags.2?Reaction | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| blocked | 0 | Controlled by `flags`; present when this bit is set. |
| blocked_my_stories_from | 1 | Controlled by `flags`; present when this bit is set. |
| reaction | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoryView
```

Public access: `miniproto.raw.types.StoryView`.

## Result family

[`StoryView`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-view.md)

## Relationships

- Result family: [`StoryView`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-view.md)
- Related constructors: [`storyViewPublicForward`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-view-public-forward.md), [`storyViewPublicRepost`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-view-public-repost.md)
- Accepted by: [`stories.storyViewsList`](https://edm115.github.io/miniproto/reference/telegram/types/stories/story-views-list.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
