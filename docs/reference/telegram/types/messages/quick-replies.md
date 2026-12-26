---
title: "messages.quickReplies"
description: "Telegram type messages.quickReplies returning messages.QuickReplies."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.quickReplies"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc68d6695"
---

## Signature

```tl
messages.quickReplies#c68d6695 quick_replies:Vector<QuickReply> messages:Vector<Message> chats:Vector<Chat> users:Vector<User> = messages.QuickReplies;
```

## Result type

`messages.QuickReplies`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| quick_replies | Vector<QuickReply> | — | — |  |
| messages | Vector<Message> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesQuickReplies
```

Public access: `miniproto.raw.types.MessagesQuickReplies`.

## Result family

[`messages.QuickReplies`](/reference/telegram/types/results/messages-quick-replies/)

## Relationships

- Result family: [`messages.QuickReplies`](/reference/telegram/types/results/messages-quick-replies/)
- Related constructors: [`messages.quickRepliesNotModified`](/reference/telegram/types/messages/quick-replies-not-modified/)
- Returned by: [`messages.getQuickReplies()`](/reference/telegram/functions/messages/get-quick-replies/)

[Schema sources](/reference/telegram/#provenance)
