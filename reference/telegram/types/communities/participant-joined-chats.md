# communities.participantJoinedChats

Source: https://edm115.github.io/miniproto/reference/telegram/types/communities/participant-joined-chats/

## Signature

```tl
communities.participantJoinedChats#8d78512a creator_chat_ids:Vector<long> joined_chat_ids:Vector<long> chats:Vector<Chat> users:Vector<User> = communities.ParticipantJoinedChats;
```

## Result type

`communities.ParticipantJoinedChats`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| creator_chat_ids | Vector<long> | — | — |  |
| joined_chat_ids | Vector<long> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import CommunitiesParticipantJoinedChats
```

Public access: `miniproto.raw.types.CommunitiesParticipantJoinedChats`.

## Result family

[`communities.ParticipantJoinedChats`](https://edm115.github.io/miniproto/reference/telegram/types/results/communities-participant-joined-chats.md)

## Relationships

- Result family: [`communities.ParticipantJoinedChats`](https://edm115.github.io/miniproto/reference/telegram/types/results/communities-participant-joined-chats.md)
- Returned by: [`communities.getParticipantJoinedChats()`](https://edm115.github.io/miniproto/reference/telegram/functions/communities/get-participant-joined-chats.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
