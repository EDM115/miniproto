# feed.feedMessages

Source: https://edm115.github.io/miniproto/reference/telegram/types/feed/feed-messages/

## Signature

```tl
feed.feedMessages#b5704d14 flags:# settings:FeedSettings max_position:flags.0?FeedPosition min_position:flags.1?FeedPosition read_max_position:flags.2?FeedPosition messages:Vector<Message> chats:Vector<Chat> users:Vector<User> = feed.FeedMessages;
```

## Result type

`feed.FeedMessages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| settings | FeedSettings | — | — |  |
| max_position | flags.0?FeedPosition | flags.0 | — |  |
| min_position | flags.1?FeedPosition | flags.1 | — |  |
| read_max_position | flags.2?FeedPosition | flags.2 | — |  |
| messages | Vector<Message> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| max_position | 0 | Controlled by `flags`; present when this bit is set. |
| min_position | 1 | Controlled by `flags`; present when this bit is set. |
| read_max_position | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import FeedFeedMessages
```

Public access: `miniproto.raw.types.FeedFeedMessages`.

## Result family

[`feed.FeedMessages`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-feed-messages.md)

## Relationships

- Result family: [`feed.FeedMessages`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-feed-messages.md)
- Related constructors: [`feed.feedMessagesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/feed/feed-messages-not-modified.md)
- Returned by: [`feed.getFeed()`](https://edm115.github.io/miniproto/reference/telegram/functions/feed/get-feed.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
