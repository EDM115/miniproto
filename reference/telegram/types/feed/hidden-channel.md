# feed.hiddenChannel

Source: https://edm115.github.io/miniproto/reference/telegram/types/feed/hidden-channel/

## Signature

```tl
feed.hiddenChannel#b1e5b0c4 peer:Peer hidden_at:int = feed.HiddenChannel;
```

## Result type

`feed.HiddenChannel`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |
| hidden_at | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import FeedHiddenChannel
```

Public access: `miniproto.raw.types.FeedHiddenChannel`.

## Result family

[`feed.HiddenChannel`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-hidden-channel.md)

## Relationships

- Result family: [`feed.HiddenChannel`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-hidden-channel.md)
- Accepted by: [`feed.hiddenChannels`](https://edm115.github.io/miniproto/reference/telegram/types/feed/hidden-channels.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
