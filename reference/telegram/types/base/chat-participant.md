# chatParticipant

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/chat-participant/

## Signature

```tl
chatParticipant#38e79fde flags:# user_id:long inviter_id:long date:int rank:flags.0?string = ChatParticipant;
```

## Result type

`ChatParticipant`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| user_id | long | — | — |  |
| inviter_id | long | — | — |  |
| date | int | — | — |  |
| rank | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| rank | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChatParticipant
```

Public access: `miniproto.raw.types.ChatParticipant`.

## Result family

[`ChatParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-participant.md)

## Relationships

- Result family: [`ChatParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-participant.md)
- Related constructors: [`chatParticipantAdmin`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-participant-admin.md), [`chatParticipantCreator`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-participant-creator.md)
- Accepted by: [`chatParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-participants.md), [`chatParticipantsForbidden`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-participants-forbidden.md), [`updateChatParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-chat-participant.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
