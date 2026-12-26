---
title: "messages.dialogFilters"
description: "Telegram type messages.dialogFilters returning messages.DialogFilters."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.dialogFilters"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2ad93719"
---

## Signature

```tl
messages.dialogFilters#2ad93719 flags:# tags_enabled:flags.0?true filters:Vector<DialogFilter> = messages.DialogFilters;
```

## Result type

`messages.DialogFilters`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| tags_enabled | flags.0?true | flags.0 | — |  |
| filters | Vector<DialogFilter> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| tags_enabled | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesDialogFilters
```

Public access: `miniproto.raw.types.MessagesDialogFilters`.

## Result family

[`messages.DialogFilters`](/reference/telegram/types/results/messages-dialog-filters/)

## Relationships

- Result family: [`messages.DialogFilters`](/reference/telegram/types/results/messages-dialog-filters/)
- Returned by: [`messages.getDialogFilters()`](/reference/telegram/functions/messages/get-dialog-filters/)

[Schema sources](/reference/telegram/#provenance)
