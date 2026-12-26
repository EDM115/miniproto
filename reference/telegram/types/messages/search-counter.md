# messages.searchCounter

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/search-counter/

## Signature

```tl
messages.searchCounter#e844ebff flags:# inexact:flags.1?true filter:MessagesFilter count:int = messages.SearchCounter;
```

## Result type

`messages.SearchCounter`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| inexact | flags.1?true | flags.1 | — |  |
| filter | MessagesFilter | — | — |  |
| count | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| inexact | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesSearchCounter
```

Public access: `miniproto.raw.types.MessagesSearchCounter`.

## Result family

[`messages.SearchCounter`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-search-counter.md)

## Relationships

- Result family: [`messages.SearchCounter`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-search-counter.md)
- Returned by: [`messages.getSearchCounters()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-search-counters.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
