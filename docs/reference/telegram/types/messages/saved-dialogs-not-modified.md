---
title: "messages.savedDialogsNotModified"
description: "Telegram type messages.savedDialogsNotModified returning messages.SavedDialogs."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.savedDialogsNotModified"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc01f6fe8"
---

## Signature

```tl
messages.savedDialogsNotModified#c01f6fe8 count:int = messages.SavedDialogs;
```

## Result type

`messages.SavedDialogs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesSavedDialogsNotModified
```

Public access: `miniproto.raw.types.MessagesSavedDialogsNotModified`.

## Result family

[`messages.SavedDialogs`](/reference/telegram/types/results/messages-saved-dialogs/)

## Relationships

- Result family: [`messages.SavedDialogs`](/reference/telegram/types/results/messages-saved-dialogs/)
- Related constructors: [`messages.savedDialogs`](/reference/telegram/types/messages/saved-dialogs/), [`messages.savedDialogsSlice`](/reference/telegram/types/messages/saved-dialogs-slice/)
- Returned by: [`messages.getPinnedSavedDialogs()`](/reference/telegram/functions/messages/get-pinned-saved-dialogs/), [`messages.getSavedDialogs()`](/reference/telegram/functions/messages/get-saved-dialogs/), [`messages.getSavedDialogsByID()`](/reference/telegram/functions/messages/get-saved-dialogs-by-id/)

[Schema sources](/reference/telegram/#provenance)
