# feed.hiddenChannels

Source: https://edm115.github.io/miniproto/reference/telegram/types/feed/hidden-channels/

## Signature

```tl
feed.hiddenChannels#0a5c48fa count:int items:Vector<feed.HiddenChannel> chats:Vector<Chat> users:Vector<User> next_offset:string = feed.HiddenChannels;
```

## Result type

`feed.HiddenChannels`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| items | Vector<feed.HiddenChannel> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| next_offset | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import FeedHiddenChannels
```

Public access: `miniproto.raw.types.FeedHiddenChannels`.

## Result family

[`feed.HiddenChannels`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-hidden-channels.md)

## Relationships

- Result family: [`feed.HiddenChannels`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-hidden-channels.md)
- Returned by: [`feed.getHiddenChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/feed/get-hidden-channels.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
