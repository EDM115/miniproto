# postInteractionCountersStory

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/post-interaction-counters-story/

## Signature

```tl
postInteractionCountersStory#8a480e27 story_id:int views:int forwards:int reactions:int = PostInteractionCounters;
```

## Result type

`PostInteractionCounters`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| story_id | int | — | — |  |
| views | int | — | — |  |
| forwards | int | — | — |  |
| reactions | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import PostInteractionCountersStory
```

Public access: `miniproto.raw.types.PostInteractionCountersStory`.

## Result family

[`PostInteractionCounters`](https://edm115.github.io/miniproto/reference/telegram/types/results/post-interaction-counters.md)

## Relationships

- Result family: [`PostInteractionCounters`](https://edm115.github.io/miniproto/reference/telegram/types/results/post-interaction-counters.md)
- Related constructors: [`postInteractionCountersMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/post-interaction-counters-message.md)
- Accepted by: [`stats.broadcastStats`](https://edm115.github.io/miniproto/reference/telegram/types/stats/broadcast-stats.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
