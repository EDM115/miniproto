# inputDialogPeerCommunity

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-dialog-peer-community/

## Signature

```tl
inputDialogPeerCommunity#69ef72c4 community:InputChannel = InputDialogPeer;
```

## Result type

`InputDialogPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| community | InputChannel | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputDialogPeerCommunity
```

Public access: `miniproto.raw.types.InputDialogPeerCommunity`.

## Result family

[`InputDialogPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-dialog-peer.md)

## Relationships

- Result family: [`InputDialogPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-dialog-peer.md)
- Related constructors: [`inputDialogPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-dialog-peer.md), [`inputDialogPeerFolder`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-dialog-peer-folder.md)
- Accepted by: [`messages.getPeerDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-peer-dialogs.md), [`messages.markDialogUnread()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/mark-dialog-unread.md), [`messages.reorderPinnedDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/reorder-pinned-dialogs.md), [`messages.reorderPinnedSavedDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/reorder-pinned-saved-dialogs.md), [`messages.toggleDialogPin()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/toggle-dialog-pin.md), [`messages.toggleSavedDialogPin()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/toggle-saved-dialog-pin.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
