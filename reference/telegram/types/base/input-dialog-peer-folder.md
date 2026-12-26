# inputDialogPeerFolder

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-dialog-peer-folder/

## Signature

```tl
inputDialogPeerFolder#64600527 folder_id:int = InputDialogPeer;
```

## Result type

`InputDialogPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| folder_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputDialogPeerFolder
```

Public access: `miniproto.raw.types.InputDialogPeerFolder`.

## Result family

[`InputDialogPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-dialog-peer.md)

## Relationships

- Result family: [`InputDialogPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-dialog-peer.md)
- Related constructors: [`inputDialogPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-dialog-peer.md), [`inputDialogPeerCommunity`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-dialog-peer-community.md)
- Accepted by: [`messages.getPeerDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-peer-dialogs.md), [`messages.markDialogUnread()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/mark-dialog-unread.md), [`messages.reorderPinnedDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/reorder-pinned-dialogs.md), [`messages.reorderPinnedSavedDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/reorder-pinned-saved-dialogs.md), [`messages.toggleDialogPin()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/toggle-dialog-pin.md), [`messages.toggleSavedDialogPin()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/toggle-saved-dialog-pin.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
