# publicForwardMessage

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/public-forward-message/

## Signature

```tl
publicForwardMessage#01f2bf4a message:Message = PublicForward;
```

## Result type

`PublicForward`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| message | Message | — | — |  |

## Python binding

```python
from miniproto.raw.types import PublicForwardMessage
```

Public access: `miniproto.raw.types.PublicForwardMessage`.

## Result family

[`PublicForward`](https://edm115.github.io/miniproto/reference/telegram/types/results/public-forward.md)

## Relationships

- Result family: [`PublicForward`](https://edm115.github.io/miniproto/reference/telegram/types/results/public-forward.md)
- Related constructors: [`publicForwardStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/public-forward-story.md)
- Accepted by: [`stats.publicForwards`](https://edm115.github.io/miniproto/reference/telegram/types/stats/public-forwards.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
