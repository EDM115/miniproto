# storyItemSkipped

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/story-item-skipped/

## Signature

```tl
storyItemSkipped#ffadc913 flags:# close_friends:flags.8?true live:flags.9?true id:int date:int expire_date:int = StoryItem;
```

## Result type

`StoryItem`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| close_friends | flags.8?true | flags.8 | — |  |
| live | flags.9?true | flags.9 | — |  |
| id | int | — | — |  |
| date | int | — | — |  |
| expire_date | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| close_friends | 8 | Controlled by `flags`; present when this bit is set. |
| live | 9 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoryItemSkipped
```

Public access: `miniproto.raw.types.StoryItemSkipped`.

## Result family

[`StoryItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-item.md)

## Relationships

- Result family: [`StoryItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-item.md)
- Related constructors: [`storyItem`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-item.md), [`storyItemDeleted`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-item-deleted.md)
- Accepted by: [`foundStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/found-story.md), [`messageMediaStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-story.md), [`peerStories`](https://edm115.github.io/miniproto/reference/telegram/types/base/peer-stories.md), [`publicForwardStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/public-forward-story.md), [`stories.stories`](https://edm115.github.io/miniproto/reference/telegram/types/stories/stories.md), [`storyReactionPublicRepost`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-reaction-public-repost.md), [`storyViewPublicRepost`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-view-public-repost.md), [`updateStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-story.md), [`webPageAttributeStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-story.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
