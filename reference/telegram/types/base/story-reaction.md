# storyReaction

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/story-reaction/

## Signature

```tl
storyReaction#6090d6d5 peer_id:Peer date:int reaction:Reaction = StoryReaction;
```

## Result type

`StoryReaction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer_id | Peer | — | — |  |
| date | int | — | — |  |
| reaction | Reaction | — | — |  |

## Python binding

```python
from miniproto.raw.types import StoryReaction
```

Public access: `miniproto.raw.types.StoryReaction`.

## Result family

[`StoryReaction`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-reaction.md)

## Relationships

- Result family: [`StoryReaction`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-reaction.md)
- Related constructors: [`storyReactionPublicForward`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-reaction-public-forward.md), [`storyReactionPublicRepost`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-reaction-public-repost.md)
- Accepted by: [`stories.storyReactionsList`](https://edm115.github.io/miniproto/reference/telegram/types/stories/story-reactions-list.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
