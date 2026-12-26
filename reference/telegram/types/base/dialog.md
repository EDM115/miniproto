# dialog

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/dialog/

## Signature

```tl
dialog#fc89f7f3 flags:# pinned:flags.2?true unread_mark:flags.3?true view_forum_as_messages:flags.6?true spam:flags.7?true peer:Peer top_message:int read_inbox_max_id:int read_outbox_max_id:int unread_count:int unread_mentions_count:int unread_reactions_count:int unread_poll_votes_count:int notify_settings:PeerNotifySettings pts:flags.0?int draft:flags.1?DraftMessage folder_id:flags.4?int ttl_period:flags.5?int = Dialog;
```

## Result type

`Dialog`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| pinned | flags.2?true | flags.2 | — |  |
| unread_mark | flags.3?true | flags.3 | — |  |
| view_forum_as_messages | flags.6?true | flags.6 | — |  |
| spam | flags.7?true | flags.7 | — |  |
| peer | Peer | — | — |  |
| top_message | int | — | — |  |
| read_inbox_max_id | int | — | — |  |
| read_outbox_max_id | int | — | — |  |
| unread_count | int | — | — |  |
| unread_mentions_count | int | — | — |  |
| unread_reactions_count | int | — | — |  |
| unread_poll_votes_count | int | — | — |  |
| notify_settings | PeerNotifySettings | — | — |  |
| pts | flags.0?int | flags.0 | — |  |
| draft | flags.1?DraftMessage | flags.1 | — |  |
| folder_id | flags.4?int | flags.4 | — |  |
| ttl_period | flags.5?int | flags.5 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| pinned | 2 | Controlled by `flags`; present when this bit is set. |
| unread_mark | 3 | Controlled by `flags`; present when this bit is set. |
| view_forum_as_messages | 6 | Controlled by `flags`; present when this bit is set. |
| spam | 7 | Controlled by `flags`; present when this bit is set. |
| pts | 0 | Controlled by `flags`; present when this bit is set. |
| draft | 1 | Controlled by `flags`; present when this bit is set. |
| folder_id | 4 | Controlled by `flags`; present when this bit is set. |
| ttl_period | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Dialog
```

Public access: `miniproto.raw.types.Dialog`.

## Result family

[`Dialog`](https://edm115.github.io/miniproto/reference/telegram/types/results/dialog.md)

## Relationships

- Result family: [`Dialog`](https://edm115.github.io/miniproto/reference/telegram/types/results/dialog.md)
- Related constructors: [`dialogCommunity`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-community.md), [`dialogFolder`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-folder.md)
- Accepted by: [`messages.dialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs.md), [`messages.dialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs-slice.md), [`messages.peerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/peer-dialogs.md), [`updates.channelDifferenceTooLong`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference-too-long.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
