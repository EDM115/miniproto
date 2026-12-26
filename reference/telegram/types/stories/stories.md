# stories.stories

Source: https://edm115.github.io/miniproto/reference/telegram/types/stories/stories/

## Signature

```tl
stories.stories#63c3dd0a flags:# count:int stories:Vector<StoryItem> pinned_to_top:flags.0?Vector<int> chats:Vector<Chat> users:Vector<User> = stories.Stories;
```

## Result type

`stories.Stories`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| stories | Vector<StoryItem> | — | — |  |
| pinned_to_top | flags.0?Vector<int> | flags.0 | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| pinned_to_top | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoriesStories
```

Public access: `miniproto.raw.types.StoriesStories`.

## Result family

[`stories.Stories`](https://edm115.github.io/miniproto/reference/telegram/types/results/stories-stories.md)

## Relationships

- Result family: [`stories.Stories`](https://edm115.github.io/miniproto/reference/telegram/types/results/stories-stories.md)
- Returned by: [`stories.getAlbumStories()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-album-stories.md), [`stories.getPinnedStories()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-pinned-stories.md), [`stories.getStoriesArchive()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-stories-archive.md), [`stories.getStoriesByID()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-stories-by-id.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
