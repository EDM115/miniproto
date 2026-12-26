# messageRange

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-range/

## Signature

```tl
messageRange#0ae30253 min_id:int max_id:int = MessageRange;
```

## Result type

`MessageRange`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| min_id | int | — | — |  |
| max_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessageRange
```

Public access: `miniproto.raw.types.MessageRange`.

## Result family

[`MessageRange`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-range.md)

## Relationships

- Result family: [`MessageRange`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-range.md)
- Accepted by: [`invokeWithMessagesRange()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-messages-range.md), [`channelMessagesFilter`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-messages-filter.md)
- Returned by: [`messages.getSplitRanges()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-split-ranges.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
