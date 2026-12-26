---
title: "messages.dialogs"
description: "Telegram type messages.dialogs returning messages.Dialogs."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.dialogs"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2dfdd993"
---

## Signature

```tl
messages.dialogs#2dfdd993 flags:# topics:flags.0?Vector<ForumTopic> dialogs:Vector<Dialog> messages:Vector<Message> chats:Vector<Chat> users:Vector<User> = messages.Dialogs;
```

## Result type

`messages.Dialogs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| topics | flags.0?Vector<ForumTopic> | flags.0 | — |  |
| dialogs | Vector<Dialog> | — | — |  |
| messages | Vector<Message> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| topics | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesDialogs
```

Public access: `miniproto.raw.types.MessagesDialogs`.

## Result family

[`messages.Dialogs`](/reference/telegram/types/results/messages-dialogs/)

## Relationships

- Result family: [`messages.Dialogs`](/reference/telegram/types/results/messages-dialogs/)
- Related constructors: [`messages.dialogsNotModified`](/reference/telegram/types/messages/dialogs-not-modified/), [`messages.dialogsSlice`](/reference/telegram/types/messages/dialogs-slice/)
- Returned by: [`messages.getDialogs()`](/reference/telegram/functions/messages/get-dialogs/)

[Schema sources](/reference/telegram/#provenance)
