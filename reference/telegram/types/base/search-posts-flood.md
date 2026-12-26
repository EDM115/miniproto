# searchPostsFlood

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/search-posts-flood/

## Signature

```tl
searchPostsFlood#3e0b5b6a flags:# query_is_free:flags.0?true total_daily:int remains:int wait_till:flags.1?int stars_amount:long = SearchPostsFlood;
```

## Result type

`SearchPostsFlood`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| query_is_free | flags.0?true | flags.0 | — |  |
| total_daily | int | — | — |  |
| remains | int | — | — |  |
| wait_till | flags.1?int | flags.1 | — |  |
| stars_amount | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| query_is_free | 0 | Controlled by `flags`; present when this bit is set. |
| wait_till | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SearchPostsFlood
```

Public access: `miniproto.raw.types.SearchPostsFlood`.

## Result family

[`SearchPostsFlood`](https://edm115.github.io/miniproto/reference/telegram/types/results/search-posts-flood.md)

## Relationships

- Result family: [`SearchPostsFlood`](https://edm115.github.io/miniproto/reference/telegram/types/results/search-posts-flood.md)
- Accepted by: [`messages.messagesSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages-slice.md)
- Returned by: [`channels.checkSearchPostsFlood()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/check-search-posts-flood.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
