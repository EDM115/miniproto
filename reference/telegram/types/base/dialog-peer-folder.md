# dialogPeerFolder

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-peer-folder/

## Signature

```tl
dialogPeerFolder#514519e2 folder_id:int = DialogPeer;
```

## Result type

`DialogPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| folder_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import DialogPeerFolder
```

Public access: `miniproto.raw.types.DialogPeerFolder`.

## Result family

[`DialogPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/dialog-peer.md)

## Relationships

- Result family: [`DialogPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/dialog-peer.md)
- Related constructors: [`dialogPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-peer.md), [`dialogPeerCommunity`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-peer-community.md)
- Accepted by: [`updateDialogPinned`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-dialog-pinned.md), [`updateDialogUnreadMark`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-dialog-unread-mark.md), [`updatePinnedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-pinned-dialogs.md), [`updatePinnedSavedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-pinned-saved-dialogs.md), [`updateSavedDialogPinned`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-saved-dialog-pinned.md)
- Returned by: [`messages.getDialogUnreadMarks()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-dialog-unread-marks.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
