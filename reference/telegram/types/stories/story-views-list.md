# stories.storyViewsList

Source: https://edm115.github.io/miniproto/reference/telegram/types/stories/story-views-list/

## Signature

```tl
stories.storyViewsList#59d78fc5 flags:# count:int views_count:int forwards_count:int reactions_count:int views:Vector<StoryView> chats:Vector<Chat> users:Vector<User> next_offset:flags.0?string = stories.StoryViewsList;
```

## Result type

`stories.StoryViewsList`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| views_count | int | — | — |  |
| forwards_count | int | — | — |  |
| reactions_count | int | — | — |  |
| views | Vector<StoryView> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoriesStoryViewsList
```

Public access: `miniproto.raw.types.StoriesStoryViewsList`.

## Result family

[`stories.StoryViewsList`](https://edm115.github.io/miniproto/reference/telegram/types/results/stories-story-views-list.md)

## Relationships

- Result family: [`stories.StoryViewsList`](https://edm115.github.io/miniproto/reference/telegram/types/results/stories-story-views-list.md)
- Returned by: [`stories.getStoryViewsList()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-story-views-list.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
