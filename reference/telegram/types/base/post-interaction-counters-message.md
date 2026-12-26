# postInteractionCountersMessage

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/post-interaction-counters-message/

## Signature

```tl
postInteractionCountersMessage#e7058e7f msg_id:int views:int forwards:int reactions:int = PostInteractionCounters;
```

## Result type

`PostInteractionCounters`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| msg_id | int | — | — |  |
| views | int | — | — |  |
| forwards | int | — | — |  |
| reactions | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import PostInteractionCountersMessage
```

Public access: `miniproto.raw.types.PostInteractionCountersMessage`.

## Result family

[`PostInteractionCounters`](https://edm115.github.io/miniproto/reference/telegram/types/results/post-interaction-counters.md)

## Relationships

- Result family: [`PostInteractionCounters`](https://edm115.github.io/miniproto/reference/telegram/types/results/post-interaction-counters.md)
- Related constructors: [`postInteractionCountersStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/post-interaction-counters-story.md)
- Accepted by: [`stats.broadcastStats`](https://edm115.github.io/miniproto/reference/telegram/types/stats/broadcast-stats.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
