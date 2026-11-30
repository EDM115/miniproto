---
title: "messageReplyStoryHeader"
description: "Telegram type messageReplyStoryHeader returning MessageReplyHeader."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messageReplyStoryHeader"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x0e5af939"
---

## Signature

```tl
messageReplyStoryHeader#0e5af939 peer:Peer story_id:int = MessageReplyHeader;
```

## Result type

`MessageReplyHeader`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |
| story_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessageReplyStoryHeader
```

Public access: `miniproto.raw.types.MessageReplyStoryHeader`.

## Result family

[`MessageReplyHeader`](/reference/telegram/types/results/message-reply-header/)

## Relationships

- Result family: [`MessageReplyHeader`](/reference/telegram/types/results/message-reply-header/)
- Related constructors: [`messageReplyHeader`](/reference/telegram/types/base/message-reply-header/)
- Accepted by: [`ephemeralMessage`](/reference/telegram/types/base/ephemeral-message/), [`message`](/reference/telegram/types/base/message/), [`messageService`](/reference/telegram/types/base/message-service/), [`updateShortChatMessage`](/reference/telegram/types/base/update-short-chat-message/), [`updateShortMessage`](/reference/telegram/types/base/update-short-message/)

[Schema sources](/reference/telegram/#provenance)
