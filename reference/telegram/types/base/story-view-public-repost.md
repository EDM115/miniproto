# storyViewPublicRepost

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/story-view-public-repost/

## Signature

```tl
storyViewPublicRepost#bd74cf49 flags:# blocked:flags.0?true blocked_my_stories_from:flags.1?true peer_id:Peer story:StoryItem = StoryView;
```

## Result type

`StoryView`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| blocked | flags.0?true | flags.0 | — |  |
| blocked_my_stories_from | flags.1?true | flags.1 | — |  |
| peer_id | Peer | — | — |  |
| story | StoryItem | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| blocked | 0 | Controlled by `flags`; present when this bit is set. |
| blocked_my_stories_from | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoryViewPublicRepost
```

Public access: `miniproto.raw.types.StoryViewPublicRepost`.

## Result family

[`StoryView`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-view.md)

## Relationships

- Result family: [`StoryView`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-view.md)
- Related constructors: [`storyView`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-view.md), [`storyViewPublicForward`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-view-public-forward.md)
- Accepted by: [`stories.storyViewsList`](https://edm115.github.io/miniproto/reference/telegram/types/stories/story-views-list.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
