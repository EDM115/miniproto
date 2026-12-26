---
title: "messages.dialogsNotModified"
description: "Telegram type messages.dialogsNotModified returning messages.Dialogs."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.dialogsNotModified"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf0e3e596"
---

## Signature

```tl
messages.dialogsNotModified#f0e3e596 count:int = messages.Dialogs;
```

## Result type

`messages.Dialogs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesDialogsNotModified
```

Public access: `miniproto.raw.types.MessagesDialogsNotModified`.

## Result family

[`messages.Dialogs`](/reference/telegram/types/results/messages-dialogs/)

## Relationships

- Result family: [`messages.Dialogs`](/reference/telegram/types/results/messages-dialogs/)
- Related constructors: [`messages.dialogs`](/reference/telegram/types/messages/dialogs/), [`messages.dialogsSlice`](/reference/telegram/types/messages/dialogs-slice/)
- Returned by: [`messages.getDialogs()`](/reference/telegram/functions/messages/get-dialogs/)

[Schema sources](/reference/telegram/#provenance)
