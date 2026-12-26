---
title: "messages.messageReactionsList"
description: "Telegram type messages.messageReactionsList returning messages.MessageReactionsList."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.messageReactionsList"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x31bd492d"
---

## Signature

```tl
messages.messageReactionsList#31bd492d flags:# count:int reactions:Vector<MessagePeerReaction> chats:Vector<Chat> users:Vector<User> next_offset:flags.0?string = messages.MessageReactionsList;
```

## Result type

`messages.MessageReactionsList`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| reactions | Vector<MessagePeerReaction> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesMessageReactionsList
```

Public access: `miniproto.raw.types.MessagesMessageReactionsList`.

## Result family

[`messages.MessageReactionsList`](/reference/telegram/types/results/messages-message-reactions-list/)

## Relationships

- Result family: [`messages.MessageReactionsList`](/reference/telegram/types/results/messages-message-reactions-list/)
- Returned by: [`messages.getMessageReactionsList()`](/reference/telegram/functions/messages/get-message-reactions-list/)

[Schema sources](/reference/telegram/#provenance)
