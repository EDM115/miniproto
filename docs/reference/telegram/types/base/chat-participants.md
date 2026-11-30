---
title: "chatParticipants"
description: "Telegram type chatParticipants returning ChatParticipants."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatParticipants"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x3cbc93f8"
---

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

[`ChatParticipants`](/reference/telegram/types/results/chat-participants/)

## Relationships

- Result family: [`ChatParticipants`](/reference/telegram/types/results/chat-participants/)
- Related constructors: [`chatParticipantsForbidden`](/reference/telegram/types/base/chat-participants-forbidden/)
- Accepted by: [`chatFull`](/reference/telegram/types/base/chat-full/), [`updateChatParticipants`](/reference/telegram/types/base/update-chat-participants/)

[Schema sources](/reference/telegram/#provenance)
