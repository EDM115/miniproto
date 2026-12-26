# dialogFolder

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-folder/

## Signature

```tl
dialogFolder#71bd134c flags:# pinned:flags.2?true folder:Folder peer:Peer top_message:int unread_muted_peers_count:int unread_unmuted_peers_count:int unread_muted_messages_count:int unread_unmuted_messages_count:int = Dialog;
```

## Result type

`Dialog`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| pinned | flags.2?true | flags.2 | — |  |
| folder | Folder | — | — |  |
| peer | Peer | — | — |  |
| top_message | int | — | — |  |
| unread_muted_peers_count | int | — | — |  |
| unread_unmuted_peers_count | int | — | — |  |
| unread_muted_messages_count | int | — | — |  |
| unread_unmuted_messages_count | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| pinned | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import DialogFolder
```

Public access: `miniproto.raw.types.DialogFolder`.

## Result family

[`Dialog`](https://edm115.github.io/miniproto/reference/telegram/types/results/dialog.md)

## Relationships

- Result family: [`Dialog`](https://edm115.github.io/miniproto/reference/telegram/types/results/dialog.md)
- Related constructors: [`dialog`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog.md), [`dialogCommunity`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-community.md)
- Accepted by: [`messages.dialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs.md), [`messages.dialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs-slice.md), [`messages.peerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/peer-dialogs.md), [`updates.channelDifferenceTooLong`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference-too-long.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
