# stories.storyReactionsList

Source: https://edm115.github.io/miniproto/reference/telegram/types/stories/story-reactions-list/

## Signature

```tl
stories.storyReactionsList#aa5f789c flags:# count:int reactions:Vector<StoryReaction> chats:Vector<Chat> users:Vector<User> next_offset:flags.0?string = stories.StoryReactionsList;
```

## Result type

`stories.StoryReactionsList`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| reactions | Vector<StoryReaction> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoriesStoryReactionsList
```

Public access: `miniproto.raw.types.StoriesStoryReactionsList`.

## Result family

[`stories.StoryReactionsList`](https://edm115.github.io/miniproto/reference/telegram/types/results/stories-story-reactions-list.md)

## Relationships

- Result family: [`stories.StoryReactionsList`](https://edm115.github.io/miniproto/reference/telegram/types/results/stories-story-reactions-list.md)
- Returned by: [`stories.getStoryReactionsList()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-story-reactions-list.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
