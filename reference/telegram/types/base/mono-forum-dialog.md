# monoForumDialog

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/mono-forum-dialog/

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

[`SavedDialog`](https://edm115.github.io/miniproto/reference/telegram/types/results/saved-dialog.md)

## Relationships

- Result family: [`SavedDialog`](https://edm115.github.io/miniproto/reference/telegram/types/results/saved-dialog.md)
- Related constructors: [`savedDialog`](https://edm115.github.io/miniproto/reference/telegram/types/base/saved-dialog.md)
- Accepted by: [`messages.savedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs.md), [`messages.savedDialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs-slice.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
