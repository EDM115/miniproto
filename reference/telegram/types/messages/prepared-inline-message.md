# messages.preparedInlineMessage

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/prepared-inline-message/

## Signature

```tl
messages.preparedInlineMessage#ff57708d query_id:long result:BotInlineResult peer_types:Vector<InlineQueryPeerType> cache_time:int users:Vector<User> = messages.PreparedInlineMessage;
```

## Result type

`messages.PreparedInlineMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| query_id | long | — | — |  |
| result | BotInlineResult | — | — |  |
| peer_types | Vector<InlineQueryPeerType> | — | — |  |
| cache_time | int | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesPreparedInlineMessage
```

Public access: `miniproto.raw.types.MessagesPreparedInlineMessage`.

## Result family

[`messages.PreparedInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-prepared-inline-message.md)

## Relationships

- Result family: [`messages.PreparedInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-prepared-inline-message.md)
- Returned by: [`messages.getPreparedInlineMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-prepared-inline-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
