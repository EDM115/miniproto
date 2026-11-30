---
title: "chatParticipantCreator"
description: "Telegram type chatParticipantCreator returning ChatParticipant."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatParticipantCreator"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xe1f867b8"
---

## Signature

```tl
chatParticipantCreator#e1f867b8 flags:# user_id:long rank:flags.0?string = ChatParticipant;
```

## Result type

`ChatParticipant`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| user_id | long | — | — |  |
| rank | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| rank | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChatParticipantCreator
```

Public access: `miniproto.raw.types.ChatParticipantCreator`.

## Result family

[`ChatParticipant`](/reference/telegram/types/results/chat-participant/)

## Relationships

- Result family: [`ChatParticipant`](/reference/telegram/types/results/chat-participant/)
- Related constructors: [`chatParticipant`](/reference/telegram/types/base/chat-participant/), [`chatParticipantAdmin`](/reference/telegram/types/base/chat-participant-admin/)
- Accepted by: [`chatParticipants`](/reference/telegram/types/base/chat-participants/), [`chatParticipantsForbidden`](/reference/telegram/types/base/chat-participants-forbidden/), [`updateChatParticipant`](/reference/telegram/types/base/update-chat-participant/)

[Schema sources](/reference/telegram/#provenance)
