---
title: "messages.messageViews"
description: "Telegram type messages.messageViews returning messages.MessageViews."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.messageViews"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb6c4f543"
---

## Signature

```tl
messages.messageViews#b6c4f543 views:Vector<MessageViews> chats:Vector<Chat> users:Vector<User> = messages.MessageViews;
```

## Result type

`messages.MessageViews`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| views | Vector<MessageViews> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesMessageViews
```

Public access: `miniproto.raw.types.MessagesMessageViews`.

## Result family

[`messages.MessageViews`](/reference/telegram/types/results/messages-message-views/)

## Relationships

- Result family: [`messages.MessageViews`](/reference/telegram/types/results/messages-message-views/)
- Returned by: [`messages.getMessagesViews()`](/reference/telegram/functions/messages/get-messages-views/)

[Schema sources](/reference/telegram/#provenance)
