# feedPosition

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/feed-position/

## Signature

```tl
feedPosition#5059dc73 date:int peer:Peer id:int = FeedPosition;
```

## Result type

`FeedPosition`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| date | int | — | — |  |
| peer | Peer | — | — |  |
| id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import FeedPosition
```

Public access: `miniproto.raw.types.FeedPosition`.

## Result family

[`FeedPosition`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-position.md)

## Relationships

- Result family: [`FeedPosition`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-position.md)
- Accepted by: [`feed.getFeed()`](https://edm115.github.io/miniproto/reference/telegram/functions/feed/get-feed.md), [`feed.readFeed()`](https://edm115.github.io/miniproto/reference/telegram/functions/feed/read-feed.md), [`feed.feedMessages`](https://edm115.github.io/miniproto/reference/telegram/types/feed/feed-messages.md), [`updateReadFeed`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-read-feed.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
