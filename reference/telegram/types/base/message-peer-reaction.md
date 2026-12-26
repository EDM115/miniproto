# messagePeerReaction

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-peer-reaction/

## Signature

```tl
messagePeerReaction#8c79b63c flags:# big:flags.0?true unread:flags.1?true my:flags.2?true peer_id:Peer date:int reaction:Reaction = MessagePeerReaction;
```

## Result type

`MessagePeerReaction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| big | flags.0?true | flags.0 | — |  |
| unread | flags.1?true | flags.1 | — |  |
| my | flags.2?true | flags.2 | — |  |
| peer_id | Peer | — | — |  |
| date | int | — | — |  |
| reaction | Reaction | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| big | 0 | Controlled by `flags`; present when this bit is set. |
| unread | 1 | Controlled by `flags`; present when this bit is set. |
| my | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagePeerReaction
```

Public access: `miniproto.raw.types.MessagePeerReaction`.

## Result family

[`MessagePeerReaction`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-peer-reaction.md)

## Relationships

- Result family: [`MessagePeerReaction`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-peer-reaction.md)
- Accepted by: [`messageReactions`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-reactions.md), [`messages.messageReactionsList`](https://edm115.github.io/miniproto/reference/telegram/types/messages/message-reactions-list.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
