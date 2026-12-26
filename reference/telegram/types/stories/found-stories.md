# stories.foundStories

Source: https://edm115.github.io/miniproto/reference/telegram/types/stories/found-stories/

## Signature

```tl
stories.foundStories#e2de7737 flags:# count:int stories:Vector<FoundStory> next_offset:flags.0?string chats:Vector<Chat> users:Vector<User> = stories.FoundStories;
```

## Result type

`stories.FoundStories`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| stories | Vector<FoundStory> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoriesFoundStories
```

Public access: `miniproto.raw.types.StoriesFoundStories`.

## Result family

[`stories.FoundStories`](https://edm115.github.io/miniproto/reference/telegram/types/results/stories-found-stories.md)

## Relationships

- Result family: [`stories.FoundStories`](https://edm115.github.io/miniproto/reference/telegram/types/results/stories-found-stories.md)
- Returned by: [`stories.searchPosts()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/search-posts.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
