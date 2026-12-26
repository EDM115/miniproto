---
title: "messages.inactiveChats"
description: "Telegram type messages.inactiveChats returning messages.InactiveChats."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.inactiveChats"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa927fec5"
---

## Signature

```tl
messages.inactiveChats#a927fec5 dates:Vector<int> chats:Vector<Chat> users:Vector<User> = messages.InactiveChats;
```

## Result type

`messages.InactiveChats`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| dates | Vector<int> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesInactiveChats
```

Public access: `miniproto.raw.types.MessagesInactiveChats`.

## Result family

[`messages.InactiveChats`](/reference/telegram/types/results/messages-inactive-chats/)

## Relationships

- Result family: [`messages.InactiveChats`](/reference/telegram/types/results/messages-inactive-chats/)
- Returned by: [`channels.getInactiveChannels()`](/reference/telegram/functions/channels/get-inactive-channels/)

[Schema sources](/reference/telegram/#provenance)
