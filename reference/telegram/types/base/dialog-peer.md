# dialogPeer

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-peer/

## Signature

```tl
dialogPeer#e56dbf05 peer:Peer = DialogPeer;
```

## Result type

`DialogPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |

## Python binding

```python
from miniproto.raw.types import DialogPeer
```

Public access: `miniproto.raw.types.DialogPeer`.

## Result family

[`DialogPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/dialog-peer.md)

## Relationships

- Result family: [`DialogPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/dialog-peer.md)
- Related constructors: [`dialogPeerCommunity`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-peer-community.md), [`dialogPeerFolder`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-peer-folder.md)
- Accepted by: [`updateDialogPinned`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-dialog-pinned.md), [`updateDialogUnreadMark`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-dialog-unread-mark.md), [`updatePinnedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-pinned-dialogs.md), [`updatePinnedSavedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-pinned-saved-dialogs.md), [`updateSavedDialogPinned`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-saved-dialog-pinned.md)
- Returned by: [`messages.getDialogUnreadMarks()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-dialog-unread-marks.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
