# storyReactionPublicRepost

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/story-reaction-public-repost/

## Signature

```tl
storyReactionPublicRepost#cfcd0f13 peer_id:Peer story:StoryItem = StoryReaction;
```

## Result type

`StoryReaction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer_id | Peer | — | — |  |
| story | StoryItem | — | — |  |

## Python binding

```python
from miniproto.raw.types import StoryReactionPublicRepost
```

Public access: `miniproto.raw.types.StoryReactionPublicRepost`.

## Result family

[`StoryReaction`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-reaction.md)

## Relationships

- Result family: [`StoryReaction`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-reaction.md)
- Related constructors: [`storyReaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-reaction.md), [`storyReactionPublicForward`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-reaction-public-forward.md)
- Accepted by: [`stories.storyReactionsList`](https://edm115.github.io/miniproto/reference/telegram/types/stories/story-reactions-list.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
