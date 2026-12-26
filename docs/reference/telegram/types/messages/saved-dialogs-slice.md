---
title: "messages.savedDialogsSlice"
description: "Telegram type messages.savedDialogsSlice returning messages.SavedDialogs."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.savedDialogsSlice"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x44ba9dd9"
---

## Signature

```tl
messages.savedDialogsSlice#44ba9dd9 count:int dialogs:Vector<SavedDialog> messages:Vector<Message> chats:Vector<Chat> users:Vector<User> = messages.SavedDialogs;
```

## Result type

`messages.SavedDialogs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| dialogs | Vector<SavedDialog> | — | — |  |
| messages | Vector<Message> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesSavedDialogsSlice
```

Public access: `miniproto.raw.types.MessagesSavedDialogsSlice`.

## Result family

[`messages.SavedDialogs`](/reference/telegram/types/results/messages-saved-dialogs/)

## Relationships

- Result family: [`messages.SavedDialogs`](/reference/telegram/types/results/messages-saved-dialogs/)
- Related constructors: [`messages.savedDialogs`](/reference/telegram/types/messages/saved-dialogs/), [`messages.savedDialogsNotModified`](/reference/telegram/types/messages/saved-dialogs-not-modified/)
- Returned by: [`messages.getPinnedSavedDialogs()`](/reference/telegram/functions/messages/get-pinned-saved-dialogs/), [`messages.getSavedDialogs()`](/reference/telegram/functions/messages/get-saved-dialogs/), [`messages.getSavedDialogsByID()`](/reference/telegram/functions/messages/get-saved-dialogs-by-id/)

[Schema sources](/reference/telegram/#provenance)
