# dialogPeerCommunity

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-peer-community/

## Signature

```tl
dialogPeerCommunity#2f65c8e4 community_id:long = DialogPeer;
```

## Result type

`DialogPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| community_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import DialogPeerCommunity
```

Public access: `miniproto.raw.types.DialogPeerCommunity`.

## Result family

[`DialogPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/dialog-peer.md)

## Relationships

- Result family: [`DialogPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/dialog-peer.md)
- Related constructors: [`dialogPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-peer.md), [`dialogPeerFolder`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-peer-folder.md)
- Accepted by: [`updateDialogPinned`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-dialog-pinned.md), [`updateDialogUnreadMark`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-dialog-unread-mark.md), [`updatePinnedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-pinned-dialogs.md), [`updatePinnedSavedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-pinned-saved-dialogs.md), [`updateSavedDialogPinned`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-saved-dialog-pinned.md)
- Returned by: [`messages.getDialogUnreadMarks()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-dialog-unread-marks.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
