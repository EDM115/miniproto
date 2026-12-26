---
title: "messages.dialogsSlice"
description: "Telegram type messages.dialogsSlice returning messages.Dialogs."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.dialogsSlice"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xd1747044"
---

## Signature

```tl
messages.dialogsSlice#d1747044 flags:# count:int topics:flags.0?Vector<ForumTopic> dialogs:Vector<Dialog> messages:Vector<Message> chats:Vector<Chat> users:Vector<User> = messages.Dialogs;
```

## Result type

`messages.Dialogs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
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
from miniproto.raw.types import MessagesDialogsSlice
```

Public access: `miniproto.raw.types.MessagesDialogsSlice`.

## Result family

[`messages.Dialogs`](/reference/telegram/types/results/messages-dialogs/)

## Relationships

- Result family: [`messages.Dialogs`](/reference/telegram/types/results/messages-dialogs/)
- Related constructors: [`messages.dialogs`](/reference/telegram/types/messages/dialogs/), [`messages.dialogsNotModified`](/reference/telegram/types/messages/dialogs-not-modified/)
- Returned by: [`messages.getDialogs()`](/reference/telegram/functions/messages/get-dialogs/)

[Schema sources](/reference/telegram/#provenance)
