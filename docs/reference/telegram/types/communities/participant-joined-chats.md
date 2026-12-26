---
title: "communities.participantJoinedChats"
description: "Telegram type communities.participantJoinedChats returning communities.ParticipantJoinedChats."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "communities.participantJoinedChats"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "communities"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8d78512a"
---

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

[`communities.ParticipantJoinedChats`](/reference/telegram/types/results/communities-participant-joined-chats/)

## Relationships

- Result family: [`communities.ParticipantJoinedChats`](/reference/telegram/types/results/communities-participant-joined-chats/)
- Returned by: [`communities.getParticipantJoinedChats()`](/reference/telegram/functions/communities/get-participant-joined-chats/)

[Schema sources](/reference/telegram/#provenance)
