# messages.messageReactionsList

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/message-reactions-list/

## Signature

```tl
messages.messageReactionsList#31bd492d flags:# count:int reactions:Vector<MessagePeerReaction> chats:Vector<Chat> users:Vector<User> next_offset:flags.0?string = messages.MessageReactionsList;
```

## Result type

`messages.MessageReactionsList`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| reactions | Vector<MessagePeerReaction> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesMessageReactionsList
```

Public access: `miniproto.raw.types.MessagesMessageReactionsList`.

## Result family

[`messages.MessageReactionsList`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-message-reactions-list.md)

## Relationships

- Result family: [`messages.MessageReactionsList`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-message-reactions-list.md)
- Returned by: [`messages.getMessageReactionsList()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-message-reactions-list.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
