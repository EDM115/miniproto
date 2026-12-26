# stories.allStories

Source: https://edm115.github.io/miniproto/reference/telegram/types/stories/all-stories/

## Signature

```tl
stories.allStories#6efc5e81 flags:# has_more:flags.0?true count:int state:string peer_stories:Vector<PeerStories> chats:Vector<Chat> users:Vector<User> stealth_mode:StoriesStealthMode = stories.AllStories;
```

## Result type

`stories.AllStories`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| has_more | flags.0?true | flags.0 | — |  |
| count | int | — | — |  |
| state | string | — | — |  |
| peer_stories | Vector<PeerStories> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| stealth_mode | StoriesStealthMode | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| has_more | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoriesAllStories
```

Public access: `miniproto.raw.types.StoriesAllStories`.

## Result family

[`stories.AllStories`](https://edm115.github.io/miniproto/reference/telegram/types/results/stories-all-stories.md)

## Relationships

- Result family: [`stories.AllStories`](https://edm115.github.io/miniproto/reference/telegram/types/results/stories-all-stories.md)
- Related constructors: [`stories.allStoriesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/stories/all-stories-not-modified.md)
- Returned by: [`stories.getAllStories()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-all-stories.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
