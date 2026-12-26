# feed.getHiddenChannels()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/feed/get-hidden-channels/

## Signature

```tl
feed.getHiddenChannels#ed7bf82b flags:# query:flags.0?string offset:string limit:int = feed.HiddenChannels;
```

## Result type

`feed.HiddenChannels`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| query | flags.0?string | flags.0 | — |  |
| offset | string | — | — |  |
| limit | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| query | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import FeedGetHiddenChannels
```

Public access: `miniproto.raw.functions.FeedGetHiddenChannels`.

## Result family

[`feed.HiddenChannels`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-hidden-channels.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`feed.HiddenChannels`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-hidden-channels.md)
Known selected constructors: [`feed.hiddenChannels`](https://edm115.github.io/miniproto/reference/telegram/types/feed/hidden-channels.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
