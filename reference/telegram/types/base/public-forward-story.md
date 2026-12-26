# publicForwardStory

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/public-forward-story/

## Signature

```tl
publicForwardStory#edf3add0 peer:Peer story:StoryItem = PublicForward;
```

## Result type

`PublicForward`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |
| story | StoryItem | — | — |  |

## Python binding

```python
from miniproto.raw.types import PublicForwardStory
```

Public access: `miniproto.raw.types.PublicForwardStory`.

## Result family

[`PublicForward`](https://edm115.github.io/miniproto/reference/telegram/types/results/public-forward.md)

## Relationships

- Result family: [`PublicForward`](https://edm115.github.io/miniproto/reference/telegram/types/results/public-forward.md)
- Related constructors: [`publicForwardMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/public-forward-message.md)
- Accepted by: [`stats.publicForwards`](https://edm115.github.io/miniproto/reference/telegram/types/stats/public-forwards.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
