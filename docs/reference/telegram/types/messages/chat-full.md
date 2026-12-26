---
title: "messages.chatFull"
description: "Telegram type messages.chatFull returning messages.ChatFull."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.chatFull"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe5d7d19c"
---

## Signature

```tl
messages.chatFull#e5d7d19c full_chat:ChatFull chats:Vector<Chat> users:Vector<User> = messages.ChatFull;
```

## Result type

`messages.ChatFull`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| full_chat | ChatFull | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesChatFull
```

Public access: `miniproto.raw.types.MessagesChatFull`.

## Result family

[`messages.ChatFull`](/reference/telegram/types/results/messages-chat-full/)

## Relationships

- Result family: [`messages.ChatFull`](/reference/telegram/types/results/messages-chat-full/)
- Returned by: [`channels.getFullChannel()`](/reference/telegram/functions/channels/get-full-channel/), [`messages.getFullChat()`](/reference/telegram/functions/messages/get-full-chat/)

[Schema sources](/reference/telegram/#provenance)
