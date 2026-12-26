# feed.forYouFeed

Source: https://edm115.github.io/miniproto/reference/telegram/types/feed/for-you-feed/

## Signature

```tl
feed.forYouFeed#bea16ebd flags:# items:Vector<FeedItem> chats:Vector<Chat> users:Vector<User> recommendation_id:flags.0?long = feed.ForYouFeed;
```

## Result type

`feed.ForYouFeed`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| items | Vector<FeedItem> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| recommendation_id | flags.0?long | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| recommendation_id | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import FeedForYouFeed
```

Public access: `miniproto.raw.types.FeedForYouFeed`.

## Result family

[`feed.ForYouFeed`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-for-you-feed.md)

## Relationships

- Result family: [`feed.ForYouFeed`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-for-you-feed.md)
- Returned by: [`feed.getForYou()`](https://edm115.github.io/miniproto/reference/telegram/functions/feed/get-for-you.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
