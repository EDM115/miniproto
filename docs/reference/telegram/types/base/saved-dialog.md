---
title: "savedDialog"
description: "Telegram type savedDialog returning SavedDialog."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "savedDialog"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xbd87cb6c"
---

## Signature

```tl
savedDialog#bd87cb6c flags:# pinned:flags.2?true peer:Peer top_message:int = SavedDialog;
```

## Result type

`SavedDialog`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| pinned | flags.2?true | flags.2 | — |  |
| peer | Peer | — | — |  |
| top_message | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| pinned | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SavedDialog
```

Public access: `miniproto.raw.types.SavedDialog`.

## Result family

[`SavedDialog`](/reference/telegram/types/results/saved-dialog/)

## Relationships

- Result family: [`SavedDialog`](/reference/telegram/types/results/saved-dialog/)
- Related constructors: [`monoForumDialog`](/reference/telegram/types/base/mono-forum-dialog/)
- Accepted by: [`messages.savedDialogs`](/reference/telegram/types/messages/saved-dialogs/), [`messages.savedDialogsSlice`](/reference/telegram/types/messages/saved-dialogs-slice/)

[Schema sources](/reference/telegram/#provenance)
