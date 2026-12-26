# chatParticipantsForbidden

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/chat-participants-forbidden/

## Signature

```tl
chatParticipantsForbidden#8763d3e1 flags:# chat_id:long self_participant:flags.0?ChatParticipant = ChatParticipants;
```

## Result type

`ChatParticipants`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| chat_id | long | — | — |  |
| self_participant | flags.0?ChatParticipant | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| self_participant | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChatParticipantsForbidden
```

Public access: `miniproto.raw.types.ChatParticipantsForbidden`.

## Result family

[`ChatParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-participants.md)

## Relationships

- Result family: [`ChatParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-participants.md)
- Related constructors: [`chatParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-participants.md)
- Accepted by: [`chatFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-full.md), [`updateChatParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-chat-participants.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
