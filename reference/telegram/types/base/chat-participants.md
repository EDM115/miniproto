# chatParticipants

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/chat-participants/

## Signature

```tl
chatParticipants#3cbc93f8 chat_id:long participants:Vector<ChatParticipant> version:int = ChatParticipants;
```

## Result type

`ChatParticipants`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| chat_id | long | — | — |  |
| participants | Vector<ChatParticipant> | — | — |  |
| version | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatParticipants
```

Public access: `miniproto.raw.types.ChatParticipants`.

## Result family

[`ChatParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-participants.md)

## Relationships

- Result family: [`ChatParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-participants.md)
- Related constructors: [`chatParticipantsForbidden`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-participants-forbidden.md)
- Accepted by: [`chatFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-full.md), [`updateChatParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-chat-participants.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
