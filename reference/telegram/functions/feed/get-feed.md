# feed.getFeed()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/feed/get-feed/

## Signature

```tl
feed.getFeed#9be28f71 flags:# offset_to_max_read:flags.3?true filter_id:int settings:flags.4?FeedSourcesSettings offset_position:flags.0?FeedPosition add_offset:int limit:int max_position:flags.1?FeedPosition min_position:flags.2?FeedPosition hash:long = feed.FeedMessages;
```

## Result type

`feed.FeedMessages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| offset_to_max_read | flags.3?true | flags.3 | — |  |
| filter_id | int | — | — |  |
| settings | flags.4?FeedSourcesSettings | flags.4 | — |  |
| offset_position | flags.0?FeedPosition | flags.0 | — |  |
| add_offset | int | — | — |  |
| limit | int | — | — |  |
| max_position | flags.1?FeedPosition | flags.1 | — |  |
| min_position | flags.2?FeedPosition | flags.2 | — |  |
| hash | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| offset_to_max_read | 3 | Controlled by `flags`; present when this bit is set. |
| settings | 4 | Controlled by `flags`; present when this bit is set. |
| offset_position | 0 | Controlled by `flags`; present when this bit is set. |
| max_position | 1 | Controlled by `flags`; present when this bit is set. |
| min_position | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import FeedGetFeed
```

Public access: `miniproto.raw.functions.FeedGetFeed`.

## Result family

[`feed.FeedMessages`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-feed-messages.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`FeedPosition`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-position.md), [`FeedSourcesSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-sources-settings.md)
Known selected constructors: [`feedPosition`](https://edm115.github.io/miniproto/reference/telegram/types/base/feed-position.md), [`feedSourcesSettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/feed-sources-settings.md)

## Returned types

[`feed.FeedMessages`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-feed-messages.md)
Known selected constructors: [`feed.feedMessages`](https://edm115.github.io/miniproto/reference/telegram/types/feed/feed-messages.md), [`feed.feedMessagesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/feed/feed-messages-not-modified.md)

## Related methods

[`feed.readFeed()`](https://edm115.github.io/miniproto/reference/telegram/functions/feed/read-feed.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
