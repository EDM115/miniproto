# feed.getForYou()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/feed/get-for-you/

## Signature

```tl
feed.getForYou#33b8e5eb flags:# refresh:flags.1?true query:flags.0?string limit:int = feed.ForYouFeed;
```

## Result type

`feed.ForYouFeed`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| refresh | flags.1?true | flags.1 | — |  |
| query | flags.0?string | flags.0 | — |  |
| limit | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| refresh | 1 | Controlled by `flags`; present when this bit is set. |
| query | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import FeedGetForYou
```

Public access: `miniproto.raw.functions.FeedGetForYou`.

## Result family

[`feed.ForYouFeed`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-for-you-feed.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`feed.ForYouFeed`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-for-you-feed.md)
Known selected constructors: [`feed.forYouFeed`](https://edm115.github.io/miniproto/reference/telegram/types/feed/for-you-feed.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
