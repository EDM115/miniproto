# feedItemMessageGroup

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/feed-item-message-group/

## Signature

```tl
feedItemMessageGroup#652f4c71 messages:Vector<Message> = FeedItem;
```

## Result type

`FeedItem`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| messages | Vector<Message> | — | — |  |

## Python binding

```python
from miniproto.raw.types import FeedItemMessageGroup
```

Public access: `miniproto.raw.types.FeedItemMessageGroup`.

## Result family

[`FeedItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-item.md)

## Relationships

- Result family: [`FeedItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-item.md)
- Related constructors: [`feedItemInterestCategories`](https://edm115.github.io/miniproto/reference/telegram/types/base/feed-item-interest-categories.md), [`feedItemMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/feed-item-message.md)
- Accepted by: [`feed.forYouFeed`](https://edm115.github.io/miniproto/reference/telegram/types/feed/for-you-feed.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
