# dialogCommunity

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-community/

## Signature

```tl
dialogCommunity#f78a0973 flags:# pinned:flags.2?true community_id:long notify_settings:PeerNotifySettings = Dialog;
```

## Result type

`Dialog`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| pinned | flags.2?true | flags.2 | — |  |
| community_id | long | — | — |  |
| notify_settings | PeerNotifySettings | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| pinned | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import DialogCommunity
```

Public access: `miniproto.raw.types.DialogCommunity`.

## Result family

[`Dialog`](https://edm115.github.io/miniproto/reference/telegram/types/results/dialog.md)

## Relationships

- Result family: [`Dialog`](https://edm115.github.io/miniproto/reference/telegram/types/results/dialog.md)
- Related constructors: [`dialog`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog.md), [`dialogFolder`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-folder.md)
- Accepted by: [`messages.dialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs.md), [`messages.dialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs-slice.md), [`messages.peerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/peer-dialogs.md), [`updates.channelDifferenceTooLong`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference-too-long.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
