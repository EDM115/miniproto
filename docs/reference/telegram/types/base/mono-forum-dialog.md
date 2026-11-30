---
title: "monoForumDialog"
description: "Telegram type monoForumDialog returning SavedDialog."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "monoForumDialog"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x64407ea7"
---

## Signature

```tl
monoForumDialog#64407ea7 flags:# unread_mark:flags.3?true nopaid_messages_exception:flags.4?true peer:Peer top_message:int read_inbox_max_id:int read_outbox_max_id:int unread_count:int unread_reactions_count:int draft:flags.1?DraftMessage = SavedDialog;
```

## Result type

`SavedDialog`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| unread_mark | flags.3?true | flags.3 | — |  |
| nopaid_messages_exception | flags.4?true | flags.4 | — |  |
| peer | Peer | — | — |  |
| top_message | int | — | — |  |
| read_inbox_max_id | int | — | — |  |
| read_outbox_max_id | int | — | — |  |
| unread_count | int | — | — |  |
| unread_reactions_count | int | — | — |  |
| draft | flags.1?DraftMessage | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| unread_mark | 3 | Controlled by `flags`; present when this bit is set. |
| nopaid_messages_exception | 4 | Controlled by `flags`; present when this bit is set. |
| draft | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MonoForumDialog
```

Public access: `miniproto.raw.types.MonoForumDialog`.

## Result family

[`SavedDialog`](/reference/telegram/types/results/saved-dialog/)

## Relationships

- Result family: [`SavedDialog`](/reference/telegram/types/results/saved-dialog/)
- Related constructors: [`savedDialog`](/reference/telegram/types/base/saved-dialog/)
- Accepted by: [`messages.savedDialogs`](/reference/telegram/types/messages/saved-dialogs/), [`messages.savedDialogsSlice`](/reference/telegram/types/messages/saved-dialogs-slice/)

[Schema sources](/reference/telegram/#provenance)
