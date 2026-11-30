---
title: "chatParticipantsForbidden"
description: "Telegram type chatParticipantsForbidden returning ChatParticipants."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatParticipantsForbidden"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x8763d3e1"
---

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

[`ChatParticipants`](/reference/telegram/types/results/chat-participants/)

## Relationships

- Result family: [`ChatParticipants`](/reference/telegram/types/results/chat-participants/)
- Related constructors: [`chatParticipants`](/reference/telegram/types/base/chat-participants/)
- Accepted by: [`chatFull`](/reference/telegram/types/base/chat-full/), [`updateChatParticipants`](/reference/telegram/types/base/update-chat-participants/)

[Schema sources](/reference/telegram/#provenance)
