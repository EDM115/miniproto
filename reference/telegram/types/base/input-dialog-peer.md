# inputDialogPeer

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-dialog-peer/

## Signature

```tl
inputDialogPeer#fcaafeb7 peer:InputPeer = InputDialogPeer;
```

## Result type

`InputDialogPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | InputPeer | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputDialogPeer
```

Public access: `miniproto.raw.types.InputDialogPeer`.

## Result family

[`InputDialogPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-dialog-peer.md)

## Relationships

- Result family: [`InputDialogPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-dialog-peer.md)
- Related constructors: [`inputDialogPeerCommunity`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-dialog-peer-community.md), [`inputDialogPeerFolder`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-dialog-peer-folder.md)
- Accepted by: [`messages.getPeerDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-peer-dialogs.md), [`messages.markDialogUnread()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/mark-dialog-unread.md), [`messages.reorderPinnedDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/reorder-pinned-dialogs.md), [`messages.reorderPinnedSavedDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/reorder-pinned-saved-dialogs.md), [`messages.toggleDialogPin()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/toggle-dialog-pin.md), [`messages.toggleSavedDialogPin()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/toggle-saved-dialog-pin.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
